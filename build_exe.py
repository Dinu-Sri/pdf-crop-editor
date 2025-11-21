"""
Build script to create portable executable using PyInstaller
"""

import PyInstaller.__main__
import sys
from pathlib import Path

# Get the current directory
current_dir = Path(__file__).parent

# PyInstaller arguments
args = [
    'main.py',
    '--name=PDF-Crop-Editor',
    '--onefile',
    '--windowed',
    '--icon=app_icon.ico',
    '--add-data=app_icon.ico;.',
    '--noconsole',
    '--clean',
    # Optimize
    '--strip',
    '--noupx',
    # Hidden imports
    '--hidden-import=PyQt6',
    '--hidden-import=PyQt6.QtCore',
    '--hidden-import=PyQt6.QtGui',
    '--hidden-import=PyQt6.QtWidgets',
    '--hidden-import=fitz',
    '--hidden-import=PIL',
    '--hidden-import=PIL.Image',
    '--hidden-import=PIL._imaging',
]

print("Building portable executable...")
print("This may take a few minutes...")

PyInstaller.__main__.run(args)

print("\n" + "="*60)
print("Build complete!")
print(f"Executable location: {current_dir / 'dist' / 'PDF-Crop-Editor.exe'}")
print("="*60)
