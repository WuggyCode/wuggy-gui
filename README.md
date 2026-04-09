# Wuggy GUI

Desktop application for [Wuggy](https://github.com/WuggyCode/wuggy), a multilingual pseudoword generator for psycholinguistic research.

# Download

Pre-built desktop apps are available on the [GitHub Releases page](https://github.com/WuggyCode/wuggy-gui/releases):

- **macOS** — download `Wuggy-<version>.dmg`, open it, and drag Wuggy to your Applications folder.
- **Windows** — download `Wuggy-<version>-windows.zip`, extract it, and run `Wuggy.exe`.

# Running from source

1. Install dependencies:
   ```
   pip install git+https://github.com/WuggyCode/wuggy.git
   pip install flask pywebview
   ```

2. Clone this repo and launch from its root:
   ```
   python run_gui.py
   ```
   This opens a native desktop window (powered by pywebview).

### Launch options

| Flag | Description |
|------|-------------|
| *(none)* | Opens a native desktop window |
| `--browser` | Starts the Flask server and opens your default browser |
| `--server` | Starts Flask only — no window or browser (useful for remote/headless use) |
| `--port PORT` | Use a specific port (default: auto) |
| `--host HOST` | Bind to a specific host (default: `127.0.0.1`) |

# Building the macOS app

Requires [PyInstaller](https://pyinstaller.org/) and [create-dmg](https://github.com/create-dmg/create-dmg):

```
pip install pyinstaller
brew install create-dmg
./build_dmg.sh
```

The output is `dist/Wuggy-<version>.dmg`.

# Credits

- Original code (2009): Emmanuel Keuleers
- Code revision (2020): Zen van Riel
- Flask-based GUI (2026): Emmanuel Keuleers (heavily AI assisted)

Keuleers & Brysbaert (2010). *Behavior Research Methods, 42*(3), 627–633. https://doi.org/10.3758/BRM.42.3.627
