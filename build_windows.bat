@echo off
pip install -r requirements.txt
pyinstaller --noconfirm --onefile --windowed --collect-all customtkinter --collect-all selenium --add-data "config.json;." --add-data "names.txt;." --name "ZoomJoiner_Win" gui.py
echo Windows build complete! You can find your .exe files in the 'dist' directory.
pause