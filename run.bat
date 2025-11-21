@echo off
REM Run Mouse Jiggler - Advanced Edition (Windows)

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found. Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the advanced version with all features
python mouse_jiggler_advanced.py
