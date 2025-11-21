# Changelog

All notable changes to PDF Crop Editor will be documented in this file.

## [1.0.0] - 2025-11-21

### Added
- Initial release of PDF Crop Editor
- Fast PDF loading with PyMuPDF
- Interactive crop editor with visual overlay
- Thumbnail grid view (Lightroom-style)
- Keyboard navigation and shortcuts
- Drag-to-crop with edge handles
- Quick crop buttons (top/bottom 25%)
- WebP export with quality settings
- Quality presets (Low/Medium/High)
- Auto-folder creation (named after PDF)
- Smart filename generation (filename_01.webp)
- Crop persistence per page
- Visual feedback (cropped indicator)
- Auto-advance to next page on Enter
- Reset crop functionality
- Batch export for all pages
- Open output folder after export
- Comprehensive keyboard shortcuts:
  - Navigation: Arrow keys, Home, End, Page Up/Down
  - Cropping: T (top), B (bottom), Enter (confirm), Esc (reset)
  - File operations: Ctrl+O (open), Ctrl+S (export)
  - Reset: Ctrl+R (current), Ctrl+Shift+R (all)
- High DPI support
- Modern Fusion UI theme
- Status bar with progress indicators
- Settings persistence (window geometry)
- Professional documentation suite:
  - README.md (full documentation)
  - QUICKSTART.md (60-second start)
  - BUILD.md (portable executable)
  - config.py (customization options)

### Technical Details
- Built with PyQt6 (modern Qt6 framework)
- PyMuPDF for fast PDF rendering
- Pillow for image processing and WebP export
- 144 DPI rendering (2x zoom) for quality
- Smooth transformation for thumbnails
- Efficient caching system
- WebP method 6 (best compression)

### Performance
- Optimized for speed
- Lazy loading support
- Cached thumbnails
- Minimal memory footprint
- Fast crop operations
- Batch export optimization

### Files Included
- main.py - Application entry point
- config.py - Configuration settings
- requirements.txt - Dependencies
- run.bat - Easy launcher
- test_installation.py - Dependency checker
- ui/ - User interface modules
- core/ - Core functionality
- README.md - Full documentation
- QUICKSTART.md - Quick start guide
- BUILD.md - Build instructions
- .gitignore - Git ignore rules

---

## Future Enhancements (Planned)

### Version 1.1.0 (Planned)
- [ ] Undo/Redo functionality
- [ ] Multiple crop presets (save/load)
- [ ] Custom aspect ratio constraints
- [ ] Page rotation support
- [ ] Zoom in/out for precise cropping

### Version 1.2.0 (Planned)
- [ ] Batch PDF processing (multiple files)
- [ ] PNG/JPEG export options
- [ ] Crop templates
- [ ] Recent files list
- [ ] Drag and drop PDF loading

### Version 2.0.0 (Planned)
- [ ] OCR integration (text extraction)
- [ ] Page reordering
- [ ] Merge/split operations
- [ ] Advanced filters
- [ ] Cloud storage integration
- [ ] Dark theme

---

## Known Issues

None currently reported.

## Compatibility

- Windows 10/11 (tested)
- Windows 7/8 (should work, not tested)
- macOS (requires testing)
- Linux (requires testing)

## Requirements

- Python 3.8+
- PyQt6 >= 6.6.0
- PyMuPDF >= 1.23.0
- Pillow >= 10.0.0

---

**Note:** This is version 1.0.0 - the initial release. Please report any issues or suggestions for future versions.
