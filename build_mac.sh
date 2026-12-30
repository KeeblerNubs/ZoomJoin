#!/bin/bash
# Ensure we use the virtual environment for PyInstaller if it exists
PYINSTALLER="./.venv/bin/pyinstaller"
if [ ! -f "$PYINSTALLER" ]; then
    PYINSTALLER="pyinstaller"
fi

# Clean up previous builds
rm -rf build dist

echo "Starting clean build for macOS (Intel x86_64)..."
$PYINSTALLER --noconfirm --onefile --windowed \
    --collect-all customtkinter \
    --collect-all selenium \
    --add-data "config.json:." \
    --add-data "names.txt:." \
    --target-architecture x86_64 \
    --name "ZoomJoinerGUI" gui.py

echo "Mac build complete! You can find the application in the 'dist' directory."