# PDF Crop Editor - Build Instructions

## Creating a Portable Executable

To create a standalone executable that doesn't require Python installation:

### Using PyInstaller

1. **Install PyInstaller:**
   ```powershell
   pip install pyinstaller
   ```

2. **Create executable:**
   ```powershell
   pyinstaller --name "PDF-Crop-Editor" --windowed --onefile --icon=app_icon.ico main.py
   ```

3. **Find executable:**
   - Look in the `dist/` folder
   - Copy `PDF-Crop-Editor.exe` to desired location

### Build Options

**Single File (Recommended for portability):**
```powershell
pyinstaller --name "PDF-Crop-Editor" `
    --windowed `
    --onefile `
    --add-data "README.md;." `
    main.py
```

**Folder Distribution (Faster startup):**
```powershell
pyinstaller --name "PDF-Crop-Editor" `
    --windowed `
    --add-data "README.md;." `
    main.py
```

### Advanced Build Script

Create `build.spec` for more control:

```python
# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[('README.md', '.')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='PDF-Crop-Editor',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)
```

Then build with:
```powershell
pyinstaller build.spec
```

### Distribution

Your portable package should include:
- `PDF-Crop-Editor.exe` (or the exe from dist/)
- `README.md`
- `LICENSE` (if applicable)

### Notes

- **Size**: Expect 50-100MB for the single file executable
- **Startup**: First launch may be slower (unpacking)
- **Antivirus**: Some AV software may flag PyInstaller executables (false positive)
- **Testing**: Always test the executable on a clean system

### Alternative: Portable Python

Create a fully portable package with embedded Python:

1. Download Python Embedded from python.org
2. Extract to `python-embed/` folder
3. Install dependencies into embedded Python
4. Create launcher batch file

This gives users full control and faster updates.
