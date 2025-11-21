# PDF Crop Editor 📄✂️

A fast, professional PDF cropping and image export tool built with PyQt6. Optimized for rapid workflow with keyboard shortcuts and visual feedback.

![PDF Crop Editor Interface](Interface%20UI.JPG)

## Features ✨

### Core Functionality
- **Fast PDF Loading**: Opens PDFs with optimized rendering (144 DPI)
- **Visual Grid View**: Thumbnail preview of all pages (Lightroom-style)
- **Interactive Cropping**: Visual crop overlay with drag handles
- **Keyboard Shortcuts**: Lightning-fast workflow without mouse
- **WebP Export**: High-quality image export with customizable compression
- **Batch Processing**: Process entire PDFs in one go
- **Smart Output**: Auto-creates folders named after PDF files

### Cropping Features
- **Drag-to-Crop**: Click and drag edges to adjust crop area
- **Quick Presets**: One-click top/bottom crop (25% default)
- **Visual Overlay**: Darkened areas show what will be removed
- **Crop Persistence**: Crops are remembered for each page
- **Real-time Preview**: See crops instantly as you adjust

### Export Options
- **Quality Presets**: Low (70%), Medium (85%), High (95%)
- **Custom Quality**: Fine-tune from 1-100%
- **Smart Naming**: Files named as `filename_01.webp`, `filename_02.webp`
- **Organized Output**: Each PDF gets its own folder
- **Auto-Open**: Optionally open output folder after export

## Installation 🚀

### Prerequisites
- Python 3.8 or higher
- Windows OS (tested on Windows 10/11)

### Setup

1. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

2. **Run the application:**
   ```powershell
   python main.py
   ```

## Usage Guide 📖

### Basic Workflow

1. **Open PDF**
   - Click "📂 Open PDF" or press `Ctrl+O`
   - Select your PDF file

2. **Navigate Pages**
   - Click thumbnails or use arrow keys
   - `Home`: First page
   - `End`: Last page
   - `Up/Down/Left/Right`: Navigate grid

3. **Crop Pages**
   - **Manual**: Drag the blue crop handles
   - **Quick Top**: Click "⬇ Crop Top" or press `T`
   - **Quick Bottom**: Click "⬆ Crop Bottom" or press `B`
   - **Confirm**: Press `Enter` to save and move to next page
   - **Reset**: Press `Esc` to clear current crop

4. **Export**
   - Click "💾 Export to WebP" or press `Ctrl+S`
   - Choose quality level (recommended: 85%)
   - Click "✅ Export"

### Keyboard Shortcuts ⌨️

#### Navigation
- `Ctrl+O` - Open PDF
- `Arrow Keys` - Navigate between pages
- `Home` - First page
- `End` - Last page
- `Page Up/Down` - Previous/Next page

#### Cropping
- `T` - Quick crop from top (25%)
- `B` - Quick crop from bottom (25%)
- `Enter` - Confirm crop and move to next page
- `Esc` - Reset current page crop
- `Ctrl+R` - Reset current page crop
- `Ctrl+Shift+R` - Reset all crops

#### Export
- `Ctrl+S` - Open export dialog

### Mouse Controls 🖱️

- **Click thumbnail** - Select page
- **Drag edge handles** - Adjust crop area
- **Drag corner handles** - Resize crop area
- **Hover over edges** - Cursor changes to indicate drag direction

## Project Structure 📁

```
PDF Crop Editor/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── ui/                    # User interface modules
│   ├── __init__.py
│   ├── main_window.py     # Main application window
│   ├── thumbnail_view.py  # Page grid view
│   ├── crop_editor.py     # Crop canvas and controls
│   └── export_dialog.py   # Export settings dialog
└── core/                  # Core functionality
    ├── __init__.py
    ├── pdf_loader.py      # PDF loading and rendering
    └── image_exporter.py  # WebP export functionality
```

## Technical Details 🔧

### Performance Optimizations
- **Lazy Loading**: Pages rendered on-demand
- **Cached Thumbnails**: Grid view uses pre-generated thumbnails
- **Efficient Rendering**: PyMuPDF for fast PDF parsing
- **Optimized Export**: PIL with WebP method 6 (best compression)

### Image Quality
- **Render DPI**: 144 (2x zoom for crisp output)
- **WebP Quality**: 85% default (excellent quality/size ratio)
- **Color Space**: RGB (white background for transparency)

### Supported Formats
- **Input**: PDF files (single or multi-page)
- **Output**: WebP images (modern, efficient format)

## Dependencies 📦

- **PyQt6** (≥6.6.0) - Modern Qt6 framework for Python
- **PyMuPDF** (≥1.23.0) - Fast PDF rendering (fitz)
- **Pillow** (≥10.0.0) - Image processing and WebP export

## Tips & Tricks 💡

### Fast Workflow
1. Use keyboard shortcuts exclusively for maximum speed
2. Press `Enter` after each crop to auto-advance
3. Use `T` and `B` for common top/bottom crops
4. Reset all crops with `Ctrl+Shift+R` to start over

### Quality Settings
- **Documents/Text**: 90-95% for sharp text
- **Photos**: 80-85% for good balance
- **Web Use**: 70-80% for smaller files

### Batch Processing
1. Open multi-page PDF
2. Quickly crop each page with keyboard
3. Export all at once with consistent quality

## Common Use Cases 🎯

- **Scanning Cleanup**: Remove scanner edges from documents
- **Book Processing**: Crop margins from book scans
- **Document Digitization**: Clean up scanned papers
- **Photo Albums**: Extract photos from PDF albums
- **Web Publishing**: Convert PDFs to web-friendly images

## Troubleshooting 🔍

### PDF Won't Load
- Ensure PDF is not password-protected
- Check file is not corrupted
- Try opening in another PDF viewer first

### Export Failed
- Verify write permissions to output folder
- Check sufficient disk space
- Ensure PDF name doesn't contain special characters

### Slow Performance
- Close other applications
- Reduce PDF page count (split large PDFs)
- Lower export quality setting

## Future Enhancements 🚀

Potential features for future versions:
- [ ] Undo/Redo functionality
- [ ] Multiple crop presets (save/load)
- [ ] Batch PDF processing
- [ ] Custom aspect ratio constraints
- [ ] Rotation support
- [ ] PNG/JPEG export options
- [ ] OCR integration
- [ ] Page reordering
- [ ] Merge/split operations

## License 📄

This tool is provided as-is for personal and professional use.

## Author ✍️

Professional Tool Development
Created: November 2025

---

**Enjoy fast, efficient PDF cropping! 🎉**

For issues or suggestions, please document them for future improvements.
