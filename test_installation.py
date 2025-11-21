"""
Test script to verify installation and dependencies
Run this before using the application for the first time
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing dependencies...")
    print("-" * 50)
    
    tests = [
        ("PyQt6", "PyQt6.QtWidgets"),
        ("PyQt6 Core", "PyQt6.QtCore"),
        ("PyQt6 GUI", "PyQt6.QtGui"),
        ("PyMuPDF (fitz)", "fitz"),
        ("Pillow (PIL)", "PIL"),
    ]
    
    failed = []
    
    for name, module in tests:
        try:
            __import__(module)
            print(f"✓ {name:20} - OK")
        except ImportError as e:
            print(f"✗ {name:20} - FAILED")
            failed.append((name, module, str(e)))
    
    print("-" * 50)
    
    if failed:
        print("\n❌ Some dependencies are missing:")
        for name, module, error in failed:
            print(f"   {name}: {error}")
        print("\nPlease install missing dependencies:")
        print("   pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies are installed correctly!")
        return True


def test_modules():
    """Test if application modules can be imported"""
    print("\nTesting application modules...")
    print("-" * 50)
    
    modules = [
        ("Main Window", "ui.main_window"),
        ("Thumbnail View", "ui.thumbnail_view"),
        ("Crop Editor", "ui.crop_editor"),
        ("Export Dialog", "ui.export_dialog"),
        ("PDF Loader", "core.pdf_loader"),
        ("Image Exporter", "core.image_exporter"),
    ]
    
    failed = []
    
    for name, module in modules:
        try:
            __import__(module)
            print(f"✓ {name:20} - OK")
        except ImportError as e:
            print(f"✗ {name:20} - FAILED ({str(e)})")
            failed.append((name, module))
    
    print("-" * 50)
    
    if failed:
        print("\n❌ Some application modules failed to load")
        return False
    else:
        print("\n✅ All application modules loaded successfully!")
        return True


def test_versions():
    """Display version information"""
    print("\nVersion Information:")
    print("-" * 50)
    
    print(f"Python: {sys.version.split()[0]}")
    
    try:
        import PyQt6.QtCore
        print(f"PyQt6: {PyQt6.QtCore.PYQT_VERSION_STR}")
    except:
        pass
    
    try:
        import fitz
        print(f"PyMuPDF: {fitz.version[0]}")
    except:
        pass
    
    try:
        import PIL
        print(f"Pillow: {PIL.__version__}")
    except:
        pass
    
    print("-" * 50)


def main():
    """Run all tests"""
    print("=" * 50)
    print("PDF Crop Editor - Installation Test")
    print("=" * 50)
    print()
    
    # Test Python version
    print(f"Python version: {sys.version}")
    if sys.version_info < (3, 8):
        print("❌ ERROR: Python 3.8 or higher is required")
        return False
    print()
    
    # Run tests
    deps_ok = test_imports()
    print()
    
    if deps_ok:
        modules_ok = test_modules()
        print()
        test_versions()
        print()
        
        if modules_ok:
            print("=" * 50)
            print("✅ SUCCESS! You're ready to use PDF Crop Editor")
            print("=" * 50)
            print("\nRun the application with:")
            print("   python main.py")
            print("\nOr double-click:")
            print("   run.bat")
            return True
    
    print("=" * 50)
    print("❌ FAILED! Please fix the issues above")
    print("=" * 50)
    return False


if __name__ == "__main__":
    success = main()
    print()
    input("Press Enter to exit...")
    sys.exit(0 if success else 1)
