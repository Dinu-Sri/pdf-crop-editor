@echo off
echo ========================================
echo PDF Crop Editor - Building Portable EXE
echo ========================================
echo.

REM Check if PyInstaller is installed
python -c "import PyInstaller" 2>nul
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    pip install pyinstaller
    echo.
)

echo Building executable...
python build_exe.py

echo.
echo ========================================
echo Build process completed!
echo Check the 'dist' folder for the executable
echo ========================================
pause
