"""
Configuration settings for PDF Crop Editor
Advanced users can customize these defaults
"""

# Rendering Settings
PDF_RENDER_DPI = 144  # DPI for PDF rendering (72 = 1x, 144 = 2x, 288 = 4x)
THUMBNAIL_SIZE = (200, 280)  # Thumbnail dimensions (width, height)

# Crop Editor Settings
CROP_EDGE_THRESHOLD = 10  # Pixels for edge detection sensitivity
CROP_HANDLE_SIZE = 8  # Size of crop handle squares
CROP_LINE_WIDTH = 2  # Width of crop rectangle border
CROP_OVERLAY_OPACITY = 150  # Opacity of darkened areas (0-255)

# Quick Crop Presets
QUICK_CROP_PERCENTAGE = 0.25  # 25% crop for quick crop buttons

# Export Settings
DEFAULT_WEBP_QUALITY = 85  # Default quality (1-100)
WEBP_COMPRESSION_METHOD = 6  # 0-6, higher = better compression but slower

# UI Settings
THUMBNAIL_COLUMNS = 2  # Number of columns in thumbnail grid
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 900
SPLITTER_RATIO = (400, 1000)  # Thumbnail view : Crop editor

# Colors (RGB)
COLOR_SELECTED = (33, 150, 243)  # Blue for selected items
COLOR_CROP_LINE = (66, 165, 245)  # Light blue for crop rectangle
COLOR_CROP_HANDLE = (66, 165, 245)  # Light blue for handles
COLOR_OVERLAY = (0, 0, 0)  # Black for crop overlay

# Keyboard Shortcuts (can be customized)
SHORTCUTS = {
    'open': 'Ctrl+O',
    'save': 'Ctrl+S',
    'reset': 'Ctrl+R',
    'reset_all': 'Ctrl+Shift+R',
    'quick_crop_top': 'T',
    'quick_crop_bottom': 'B',
    'confirm': 'Return',
    'cancel': 'Escape',
}

# File Naming
FILENAME_PATTERN = "{name}_{num:02d}.webp"  # Pattern for output filenames
# Available placeholders: {name} = PDF name, {num} = page number

# Performance Settings
LAZY_LOADING = True  # Load pages on-demand (recommended for large PDFs)
CACHE_THUMBNAILS = True  # Cache thumbnail images
MAX_CACHE_SIZE = 100  # Maximum number of cached pages

# Advanced Features
ENABLE_UNDO_REDO = False  # Future feature
ENABLE_BATCH_MODE = False  # Future feature
DEBUG_MODE = False  # Show debug information
