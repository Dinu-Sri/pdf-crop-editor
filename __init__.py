"""
PDF Crop Editor - Professional PDF Cropping and WebP Export Tool
Version 1.0.0
Created: November 2025

Features:
- Lightning-fast PDF cropping workflow
- Visual thumbnail grid (Lightroom-style)
- Interactive crop editor with drag handles
- Comprehensive keyboard shortcuts
- High-quality WebP export
- Batch processing support
- Smart file organization

For documentation, see README.md
For quick start, see QUICKSTART.md
For building portable exe, see BUILD.md

Dependencies:
- PyQt6 >= 6.6.0 (Modern Qt framework)
- PyMuPDF >= 1.23.0 (Fast PDF rendering)
- Pillow >= 10.0.0 (Image processing)

Usage:
    python main.py

Or use the provided launcher:
    run.bat

Project Structure:
    main.py              - Application entry point
    config.py            - Configuration settings
    ui/                  - User interface modules
        main_window.py   - Main application window
        thumbnail_view.py - Page thumbnail grid
        crop_editor.py   - Interactive crop canvas
        export_dialog.py - Export settings dialog
    core/                - Core functionality
        pdf_loader.py    - PDF loading and rendering
        image_exporter.py - WebP export engine

Author: Professional Tool Development
License: Provided as-is for personal and professional use
"""

__version__ = "1.0.0"
__author__ = "Professional Tool Development"
__license__ = "MIT"

# Application metadata
APP_NAME = "PDF Crop Editor"
APP_DESCRIPTION = "Fast PDF Cropping and WebP Export Tool"
APP_VERSION = __version__
