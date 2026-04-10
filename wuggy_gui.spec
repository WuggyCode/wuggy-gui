# -*- mode: python ; coding: utf-8 -*-
"""
PyInstaller spec for the Wuggy GUI app bundle.

Build:
    pyinstaller wuggy_gui.spec

Output:
    dist/Wuggy.app  (macOS app bundle)
    dist/Wuggy/     (Windows)
"""

import os

# Collect everything from pywebview (modules, data, binaries)
from PyInstaller.utils.hooks import collect_all, collect_data_files
webview_datas, webview_binaries, webview_hiddenimports = collect_all('webview')

# Hidden imports: dynamically loaded modules that PyInstaller can't detect.
# Language plugins are data files bundled via the datas section — not Python
# modules — so they are NOT listed here.
hidden_imports = [
    'wuggy',
    'wuggy.generators',
    'wuggy.generators.wuggygenerator',
    'wuggy.plugins',
    'wuggy.plugins.baselanguageplugin',
    'wuggy.plugins.language_data',
    'wuggy.evaluators',
    'wuggy.evaluators.ld1nn',
    'wuggy.utilities',
    'wuggy.utilities.bigramchain',
    # Flask internals not always auto-detected
    'flask',
    'jinja2',
    'werkzeug',
    'werkzeug.serving',
    'werkzeug.routing',
    'click',
    # SSL certificates for HTTPS downloads inside the bundle
    'certifi',
    # PyObjC frameworks used by pywebview on macOS
    'objc',
    'Foundation',
    'AppKit',
    'WebKit',
    'Cocoa',
] + webview_hiddenimports

# Data files: templates, static assets, and all language data
datas = [
    ('wuggy_gui/templates', 'wuggy_gui/templates'),
    ('wuggy_gui/static',    'wuggy_gui/static'),
] + webview_datas + collect_data_files('certifi')

a = Analysis(
    ['run_gui.py'],
    pathex=['.'],
    binaries=webview_binaries,
    datas=datas,
    hiddenimports=hidden_imports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['rthook_ssl.py'],
    excludes=[
        'tkinter', 'matplotlib', 'PIL', 'PyQt5', 'PyQt6',
        'PySide2', 'PySide6', 'wx', 'gi',
        # statsmodels is only used by the ld1nn evaluator, which is not
        # part of the GUI workflow. Excluding it (and its scipy/pandas deps)
        # saves ~75MB in the app bundle.
        'statsmodels', 'scipy', 'pandas', 'patsy',
    ],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='Wuggy',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # no terminal window
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Wuggy',
)

if os.sys.platform == 'darwin':
    app = BUNDLE(
        coll,
        name='Wuggy.app',
        icon='assets/wuggy.icns',
        bundle_identifier='org.wuggycode.wuggy',
        info_plist={
            'CFBundleDisplayName': 'Wuggy',
            'CFBundleShortVersionString': '1.0.0',
            'NSHighResolutionCapable': True,
            'NSRequiresAquaSystemAppearance': False,  # allow dark mode
        },
    )
