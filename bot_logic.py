@echo off
cd /d "C:\Users\Joey\Downloads\zoom-joiner-main\zoom-joiner-main"

set "PY_CMD=python"
where python >nul 2>&1 || set "PY_CMD=py"

set "ADD_DATA_ARGS="
if exist "config.json" set "ADD_DATA_ARGS=%ADD_DATA_ARGS% --add-data "config.json;.""
if exist "names.txt" set "ADD_DATA_ARGS=%ADD_DATA_ARGS% --add-data "names.txt;.""

%PY_CMD% -m PyInstaller --noconfirm --onefile --windowed ^
    --collect-all customtkinter ^
    --collect-all selenium ^
    %ADD_DATA_ARGS% ^
    --name "ZoomJoiner_Win" gui.py

if %errorlevel% neq 0 (
    echo [ERROR] Rebuild failed. See the error output above.
    pause
    exit /b 1
)

echo.
echo Rebuild complete! Updated .exe is in:
echo %CD%\dist\ZoomJoiner_Win.exe
pause