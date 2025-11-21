# PDF Crop Editor - Quick Start Guide

## 🚀 Getting Started in 60 Seconds

### Step 1: Install Dependencies
```powershell
pip install -r requirements.txt
```

### Step 2: Launch the Application
**Option A - Double-click:**
- Double-click `run.bat`

**Option B - Command line:**
```powershell
python main.py
```

### Step 3: Open Your First PDF
1. Click "📂 Open PDF" button
2. Select a PDF file from your computer

### Step 4: Crop Your First Page
1. Page 1 is automatically selected
2. Drag the blue edges to crop
3. Press `Enter` to confirm and move to next page

### Step 5: Export to WebP
1. After cropping all pages, click "💾 Export to WebP"
2. Choose quality (85% is recommended)
3. Click "✅ Export"
4. Done! Images saved in a folder next to your PDF

## ⚡ Speed Tips

### Fastest Workflow
1. Open PDF (`Ctrl+O`)
2. For each page:
   - Drag crop area
   - Press `Enter`
3. Export (`Ctrl+S`)

### Keyboard Only Workflow
1. Open PDF: `Ctrl+O`
2. Press `T` for quick top crop
3. Press `Enter` to next page
4. Repeat steps 2-3 for all pages
5. Export: `Ctrl+S`, `Enter`

### One-Handed Workflow
Use arrow keys and `Enter`:
- `→` Next page
- `T` Quick crop top
- `B` Quick crop bottom
- `Enter` Confirm and next
- `Ctrl+S` Export when done

## 📊 Common Cropping Scenarios

### Scanned Documents
**Problem:** Scanner edges visible  
**Solution:** Use quick crop buttons
- `T` to crop header
- `B` to crop footer
- `Enter` to proceed

### Book Pages
**Problem:** Book binding margins  
**Solution:** Manual edge dragging
- Drag left edge inward
- Fine-tune with mouse
- `Enter` to confirm

### Mixed Content
**Problem:** Different crops per page  
**Solution:** Page-by-page adjustment
- Crop page 1 → `Enter`
- Crop page 2 → `Enter`
- Continue...

## 🎨 Quality Guide

| Use Case | Quality | File Size | Best For |
|----------|---------|-----------|----------|
| Web Display | 70-75% | Smallest | Websites, previews |
| General Use | 80-85% | Balanced | Most scenarios |
| Archival | 90-95% | Largest | Long-term storage |
| Print-Ready | 95-100% | Very Large | Professional printing |

## 🐛 Quick Troubleshooting

**App won't start?**
```powershell
pip install --upgrade -r requirements.txt
```

**PDF won't load?**
- Remove password protection first
- Try another PDF viewer to verify file

**Can't find exported images?**
- Check folder next to PDF with same name
- Example: `document.pdf` → `document/` folder

## 💡 Pro Tips

1. **Batch Mode**: Process multiple PDFs by reopening each one
2. **Consistent Crops**: Use same quick crop button for uniform pages
3. **Preview**: Check first export, adjust quality if needed
4. **Backup**: Keep original PDFs, WebP is lossy compression

## 🎯 Example Session

```
1. Open "contract.pdf" (10 pages)
2. Page 1: Press T (crop header) → Enter
3. Pages 2-9: Press Enter (no crop needed)
4. Page 10: Press B (crop footer) → Enter
5. Ctrl+S → Quality: 85% → Export
6. Result: 10 WebP images in "contract/" folder
   Total time: 30 seconds
```

## ❓ Need Help?

- Full documentation: See `README.md`
- Keyboard shortcuts: See `README.md` shortcuts section
- Build portable exe: See `BUILD.md`

---

**Happy cropping! 📄✂️**
