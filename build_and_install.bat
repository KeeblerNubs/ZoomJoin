@echo off
setlocal enabledelayedexpansion

cd /d "C:\Users\Joey\Downloads\zoom-joiner-main\zoom-joiner-main"
if %errorlevel% neq 0 (
    echo [ERROR] Could not access the project directory.
    pause
    exit /b 1
)

echo ========================================
echo Checking for Python installation...
echo ========================================

set "PY_CMD="
where python >nul 2>&1
if %errorlevel% equ 0 (
    set "PY_CMD=python"
) else (
    where py >nul 2>&1
    if %errorlevel% equ 0 (
        set "PY_CMD=py"
    )
)

if "%PY_CMD%"=="" (
    echo [ERROR] Python is not installed or not in your PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo and CHECK "Add python.exe to PATH" during setup.
    pause
    exit /b 1
)

echo [OK] Found Python using command: %PY_CMD%

echo.
echo ========================================
echo Ensuring pip is installed and updated...
echo ========================================
%PY_CMD% -m ensurepip --upgrade
%PY_CMD% -m pip install --upgrade pip
if %errorlevel% neq 0 (
    echo [ERROR] Failed to configure pip.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installing required packages...
echo ========================================
if exist "requirements.txt" (
    %PY_CMD% -m pip install --upgrade -r requirements.txt
) else (
    %PY_CMD% -m pip install --upgrade ^
        chromedriver_autoinstaller ^
        selenium ^
        pystyle ^
        requests ^
        customtkinter ^
        "pyinstaller>=6.19.0"
)

if %errorlevel% neq 0 (
    echo [ERROR] Failed to install one or more packages.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Building Windows executable...
echo ========================================
set "TARGET_SCRIPT=gui.py"

if not exist "%TARGET_SCRIPT%" (
    echo [ERROR] Could not find "%TARGET_SCRIPT%" in %CD%.
    pause
    exit /b 1
)

set "ADD_DATA_ARGS="
if exist "config.json" set "ADD_DATA_ARGS=%ADD_DATA_ARGS% --add-data "config.json;.""
if exist "names.txt" set "ADD_DATA_ARGS=%ADD_DATA_ARGS% --add-data "names.txt;.""

%PY_CMD% -m PyInstaller --noconfirm --onefile --windowed ^
    --collect-all customtkinter ^
    --collect-all selenium ^
    %ADD_DATA_ARGS% ^
    --name "ZoomJoiner_Win" "%TARGET_SCRIPT%"

if %errorlevel% neq 0 (
    echo [ERROR] PyInstaller build failed. See the error output above.
    pause
    exit /b 1
)

echo.
echo Windows build complete! You can find your .exe in:
echo %CD%\dist\ZoomJoiner_Win.exe
pause