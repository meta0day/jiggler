@echo off
REM Setup script for Mouse Jiggler (Windows)

echo ===================================
echo Mouse Jiggler Setup
echo ===================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation.
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo Installing dependencies...
pip install -r requirements.txt

echo.
echo ===================================
echo Setup Complete!
echo ===================================
echo.
echo To run the application:
echo 1. Activate the virtual environment:
echo    venv\Scripts\activate.bat
echo.
echo 2. Run the basic version:
echo    python mouse_jiggler.py
echo.
echo 3. Run the version with system tray support:
echo    python mouse_jiggler_tray.py
echo.
echo To deactivate the virtual environment:
echo    deactivate
echo.
pause
