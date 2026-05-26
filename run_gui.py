#!/usr/bin/env python3
"""
Launch the Wuggy GUI.

Without --browser: opens a native app window via pywebview.
With --browser:    starts Flask and opens the default browser instead.
With --server:     starts Flask only (no window/browser), for CLI/remote use.
"""
import argparse
import socket
import sys
import threading

from wuggy_gui.app import app


def find_free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def start_flask(host, port, debug):
    app.run(host=host, port=port, debug=debug, use_reloader=False)


def _fatal_error_dialog(exc):
    """Show a native error dialog when the app crashes on startup.

    When running as a frozen bundle with console=False the user gets no
    feedback at all if an unhandled exception occurs.  This writes a
    crash log next to the executable *and* tries to pop up a message box
    so the user knows something went wrong.
    """
    import os
    import traceback

    tb = traceback.format_exception(type(exc), exc, exc.__traceback__)
    tb_text = "".join(tb)

    # Write a log file next to the executable (or cwd as fallback)
    try:
        if getattr(sys, "frozen", False):
            log_dir = os.path.dirname(sys.executable)
        else:
            log_dir = os.getcwd()
        log_path = os.path.join(log_dir, "wuggy_crash.log")
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(tb_text)
    except OSError:
        log_path = None

    # Best-effort native message box (Windows only; elsewhere falls through)
    msg = f"Wuggy failed to start.\n\n{exc}"
    if log_path:
        msg += f"\n\nDetails saved to:\n{log_path}"

    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.user32.MessageBoxW(
                0, msg, "Wuggy – Startup Error", 0x10  # MB_ICONERROR
            )
        except Exception:
            pass
    elif sys.platform == "darwin":
        try:
            import subprocess
            # AppleScript native alert — no extra dependencies needed
            apple_msg = msg.replace("\\", "\\\\").replace('"', '\\"')
            subprocess.run([
                "osascript", "-e",
                f'display alert "Wuggy – Startup Error" message "{apple_msg}" as critical',
            ], timeout=30)
        except Exception:
            pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Wuggy GUI")
    parser.add_argument("--port", type=int, default=None)
    parser.add_argument("--host", type=str, default="127.0.0.1")
    parser.add_argument("--debug", action="store_true")
    parser.add_argument("--browser", action="store_true",
                        help="Open in the default browser instead of a native window")
    parser.add_argument("--server", action="store_true",
                        help="Run Flask server only (no window or browser)")
    args = parser.parse_args()

    port = args.port or find_free_port()
    url = f"http://{args.host}:{port}"

    try:
        if args.server:
            print(f"Wuggy server running at {url}")
            app.run(host=args.host, port=port, debug=args.debug)

        elif args.browser:
            import webbrowser
            t = threading.Thread(target=start_flask, args=(args.host, port, args.debug), daemon=True)
            t.start()
            # Give Flask a moment to start before opening the browser
            threading.Timer(1.0, lambda: webbrowser.open(url)).start()
            t.join()

        else:
            try:
                import webview
            except ImportError:
                print("pywebview is not installed. "
                      "Run with --browser to use the default browser instead.")
                sys.exit(1)

            class Api:
                def save_file_dialog(self, default_name="wuggy_results.csv"):
                    """Open a native save-file dialog and return the chosen path."""
                    result = webview.windows[0].create_file_dialog(
                        webview.SAVE_DIALOG,
                        save_filename=default_name,
                        file_types=("CSV Files (*.csv)",),
                    )
                    if result:
                        return result if isinstance(result, str) else result[0]
                    return None

            t = threading.Thread(target=start_flask, args=(args.host, port, args.debug), daemon=True)
            t.start()

            webview.create_window("Wuggy", url, width=1280, height=800, min_size=(800, 600),
                                  js_api=Api())

            gui = 'edgechromium' if sys.platform == 'win32' else None
            try:
                webview.start(gui=gui)
            except Exception:
                if not gui:
                    raise
                try:
                    webview.start()
                except Exception:
                    import webbrowser
                    webbrowser.open(url)
                    t.join()

    except Exception as exc:
        # In frozen/no-console mode this is the only way the user sees the error.
        if getattr(sys, "frozen", False):
            _fatal_error_dialog(exc)
        raise
