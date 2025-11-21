@echo off
REM PDF Crop Editor Launcher
REM This batch file launches the PDF Crop Editor application

echo ========================================
echo   PDF Crop Editor
echo   Fast PDF Cropping and WebP Export
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

REM Check if dependencies are installed
echo Checking dependencies...
python -c "import PyQt6" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Launch the application
echo Starting PDF Crop Editor...
echo.
python main.py

if errorlevel 1 (
    echo.
    echo Application exited with error
    pause
)
