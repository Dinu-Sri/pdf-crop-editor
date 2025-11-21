# Installation Guide - PDF Crop Editor

## System Requirements

### Minimum Requirements
- **OS**: Windows 7/8/10/11, macOS 10.14+, or Linux
- **Python**: 3.8 or higher
- **RAM**: 2GB minimum (4GB recommended)
- **Disk**: 200MB for application + dependencies
- **Display**: 1024x768 minimum (1920x1080 recommended)

### Recommended Requirements
- **OS**: Windows 10/11
- **Python**: 3.10 or higher
- **RAM**: 8GB
- **Disk**: 1GB free space
- **Display**: 1920x1080 or higher with high DPI support

---

## Installation Steps

### Method 1: Quick Install (Recommended)

**Windows:**
```powershell
# 1. Open PowerShell in the PDF Crop Editor folder
cd "C:\Users\User\Desktop\PDF Crop Editor"

# 2. Install dependencies
pip install -r requirements.txt

# 3. Test installation
python test_installation.py

# 4. Run application
python main.py
```

**Alternatively, use the launcher:**
- Double-click `run.bat`

---

### Method 2: Step-by-Step Install

#### Step 1: Verify Python Installation

```powershell
python --version
```

Expected output: `Python 3.8.x` or higher

**If Python is not installed:**
1. Download from [python.org](https://www.python.org/downloads/)
2. Run installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH"
4. Complete installation
5. Restart terminal

#### Step 2: Navigate to Project Folder

```powershell
cd "C:\Users\User\Desktop\PDF Crop Editor"
```

#### Step 3: (Optional) Create Virtual Environment

**Recommended for isolation:**

```powershell
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
.\venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

You should see `(venv)` in your prompt.

#### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt
```

This will install:
- PyQt6 (GUI framework)
- PyMuPDF (PDF rendering)
- Pillow (Image processing)

**Expected install time:** 2-5 minutes depending on internet speed

#### Step 5: Verify Installation

```powershell
python test_installation.py
```

**Expected output:**
```
==================================================
PDF Crop Editor - Installation Test
==================================================

Testing dependencies...
--------------------------------------------------
✓ PyQt6                - OK
✓ PyQt6 Core           - OK
✓ PyQt6 GUI            - OK
✓ PyMuPDF (fitz)       - OK
✓ Pillow (PIL)         - OK
--------------------------------------------------

✅ All dependencies are installed correctly!

Testing application modules...
--------------------------------------------------
✓ Main Window          - OK
✓ Thumbnail View       - OK
✓ Crop Editor          - OK
✓ Export Dialog        - OK
✓ PDF Loader           - OK
✓ Image Exporter       - OK
--------------------------------------------------

✅ All application modules loaded successfully!

Version Information:
--------------------------------------------------
Python: 3.10.x
PyQt6: 6.6.x
PyMuPDF: 1.23.x
Pillow: 10.x.x
--------------------------------------------------

==================================================
✅ SUCCESS! You're ready to use PDF Crop Editor
==================================================
```

#### Step 6: Launch Application

```powershell
python main.py
```

Or double-click `run.bat`

---

## Troubleshooting

### Problem: "Python is not recognized"

**Solution:**
1. Python not in PATH
2. Reinstall Python with "Add to PATH" checked
3. Or add manually:
   - Search "Environment Variables" in Windows
   - Edit System PATH
   - Add Python installation directory

### Problem: "pip is not recognized"

**Solution:**
```powershell
python -m pip install -r requirements.txt
```

### Problem: "Permission denied" when installing

**Solution (Windows):**
```powershell
pip install --user -r requirements.txt
```

**Solution (macOS/Linux):**
```bash
pip3 install --user -r requirements.txt
```

### Problem: Import errors after installation

**Solution:**
```powershell
# Upgrade pip
python -m pip install --upgrade pip

# Reinstall dependencies
pip uninstall -y PyQt6 PyMuPDF Pillow
pip install -r requirements.txt
```

### Problem: Qt platform plugin error

**Solution (Windows):**
```powershell
pip install --force-reinstall PyQt6
```

### Problem: Application crashes on startup

**Checklist:**
1. Run `python test_installation.py` - do all tests pass?
2. Check Python version: `python --version` (need 3.8+)
3. Try with virtual environment (see Step 3)
4. Check error message in terminal

### Problem: PDF won't load

**Common causes:**
- PDF is password-protected → Remove password first
- PDF is corrupted → Try opening in Adobe Reader
- Insufficient permissions → Move PDF to Documents folder

### Problem: Export fails

**Common causes:**
- No write permission → Run as administrator
- Disk full → Free up space
- Antivirus blocking → Add exception
- Special characters in filename → Rename PDF

---

## Platform-Specific Notes

### Windows

**Recommended:**
- Use PowerShell (not Command Prompt)
- Keep Python in default location
- Disable antivirus temporarily during first run

**Common issues:**
- Long path names: Move project closer to C:\
- Antivirus: Add folder to exclusions

### macOS

**Installation:**
```bash
# Install Python (if not installed)
brew install python3

# Install dependencies
pip3 install -r requirements.txt

# Run application
python3 main.py
```

**Common issues:**
- May need to install Xcode Command Line Tools:
  ```bash
  xcode-select --install
  ```

### Linux

**Installation (Ubuntu/Debian):**
```bash
# Install Python and pip
sudo apt update
sudo apt install python3 python3-pip

# Install Qt dependencies
sudo apt install python3-pyqt6

# Install other dependencies
pip3 install -r requirements.txt

# Run application
python3 main.py
```

**Common issues:**
- May need libGL: `sudo apt install libgl1`

---

## Verify Installation Checklist

Before using the application, verify:

- [ ] Python 3.8+ installed
- [ ] All dependencies installed (`pip list` shows PyQt6, PyMuPDF, Pillow)
- [ ] `test_installation.py` runs successfully
- [ ] Application launches without errors
- [ ] Can open a sample PDF
- [ ] Can crop a page
- [ ] Can export to WebP

---

## Uninstallation

### Remove Application
Simply delete the "PDF Crop Editor" folder

### Remove Dependencies (optional)
```powershell
pip uninstall PyQt6 PyMuPDF Pillow
```

### Remove Virtual Environment (if created)
Delete the `venv` folder

---

## Updating

### Update Application
Replace all files with new version (keep your PDFs elsewhere)

### Update Dependencies
```powershell
pip install --upgrade -r requirements.txt
```

---

## Creating Desktop Shortcut (Windows)

1. Right-click `run.bat`
2. Select "Create shortcut"
3. Move shortcut to Desktop
4. (Optional) Rename to "PDF Crop Editor"
5. (Optional) Right-click → Properties → Change Icon

---

## Performance Tips

### For Large PDFs (100+ pages)
1. Use SSD for faster loading
2. Close other applications
3. Consider splitting PDF into smaller files

### For Slow Systems
1. Lower render quality in `config.py`:
   ```python
   PDF_RENDER_DPI = 72  # Lower DPI
   ```
2. Close thumbnail view (future feature)

### For Best Quality
1. Keep default settings (144 DPI)
2. Export at 90-95% quality
3. Ensure adequate disk space

---

## Getting Help

1. **Read documentation:**
   - `README.md` - Full documentation
   - `QUICKSTART.md` - Quick start guide
   - `ARCHITECTURE.md` - Technical details

2. **Run diagnostics:**
   ```powershell
   python test_installation.py
   ```

3. **Check configuration:**
   - Review `config.py` for customization
   - Reset settings by deleting settings file

4. **Test with sample PDF:**
   - Try a small, simple PDF first
   - Verify it opens in other PDF readers

---

## Advanced: Building Portable Executable

See `BUILD.md` for instructions on creating a standalone `.exe` file that doesn't require Python installation.

---

## Success!

If you've completed these steps, you should see:

```
┌─────────────────────────────────────┐
│   PDF Crop Editor - Fast Workflow   │
├─────────────────────────────────────┤
│  📂 Open PDF    💾 Export           │
├─────────────────────────────────────┤
│  [Thumbnails]    [Crop Editor]      │
│                                     │
│  Ready - Open a PDF to start        │
└─────────────────────────────────────┘
```

**Congratulations! You're ready to crop PDFs!** 🎉

---

## Quick Reference

**Start application:**
```powershell
python main.py
```

**Update dependencies:**
```powershell
pip install --upgrade -r requirements.txt
```

**Test installation:**
```powershell
python test_installation.py
```

**Use launcher:**
```
Double-click run.bat
```
