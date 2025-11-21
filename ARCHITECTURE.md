# PDF Crop Editor - Architecture & Workflow Diagrams

## Application Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      MAIN APPLICATION                        │
│                        (main.py)                             │
│  - QApplication initialization                               │
│  - High DPI support                                          │
│  - Style configuration                                       │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    MAIN WINDOW                               │
│                  (ui/main_window.py)                         │
│  - Central workflow coordinator                              │
│  - Toolbar & status bar                                      │
│  - Keyboard shortcuts                                        │
│  - State management (crop data)                              │
└──────┬────────────────────────────┬─────────────────────────┘
       │                            │
       ▼                            ▼
┌──────────────────┐      ┌─────────────────────────┐
│ THUMBNAIL VIEW   │      │   CROP EDITOR           │
│ (thumbnail_view) │      │   (crop_editor.py)      │
│                  │      │                         │
│ - Grid layout    │      │ ┌─────────────────────┐ │
│ - Page selection │      │ │   CROP CANVAS       │ │
│ - Keyboard nav   │      │ │ - Visual overlay    │ │
│ - Visual status  │      │ │ - Drag handles      │ │
│                  │      │ │ - Edge detection    │ │
└────────┬─────────┘      │ │ - Mouse tracking    │ │
         │                │ └─────────────────────┘ │
         │                │                         │
         │                │ - Quick crop buttons    │
         │                │ - Instructions          │
         │                └────────────┬────────────┘
         │                             │
         ▼                             ▼
┌─────────────────────────────────────────────────────────────┐
│                      CORE LAYER                              │
├──────────────────────────────┬──────────────────────────────┤
│      PDF LOADER              │    IMAGE EXPORTER            │
│    (core/pdf_loader.py)      │  (core/image_exporter.py)    │
│                              │                              │
│ - PyMuPDF integration        │ - PIL/Pillow integration     │
│ - Page rendering (144 DPI)   │ - WebP compression           │
│ - Thumbnail generation       │ - Crop application           │
│ - QImage conversion          │ - Quality settings           │
└──────────────────────────────┴──────────────────────────────┘
```

## Data Flow Diagram

```
USER ACTION              DATA FLOW                OUTPUT
    │                       │                        │
    │                       ▼                        │
┌───┴────┐         ┌──────────────┐                 │
│ Open   │────────>│ PDF Document │                 │
│  PDF   │         │    (binary)  │                 │
└────────┘         └──────┬───────┘                 │
                          │                         │
                          ▼                         │
                   ┌─────────────┐                  │
                   │ PDF Loader  │                  │
                   │  - Parse    │                  │
                   │  - Render   │                  │
                   └──────┬──────┘                  │
                          │                         │
             ┌────────────┼────────────┐            │
             ▼            ▼            ▼            │
      ┌──────────┐  ┌──────────┐  ┌──────────┐     │
      │Full Image│  │Thumbnail │  │Page Info │     │
      │(QImage)  │  │(QImage)  │  │(Size)    │     │
      └────┬─────┘  └────┬─────┘  └──────────┘     │
           │             │                          │
           │             ▼                          │
           │      ┌─────────────┐                   │
           │      │Thumbnail    │                   │
           │      │Grid Display │                   │
           │      └─────────────┘                   │
           │                                        │
           ▼                                        │
    ┌─────────────┐                                 │
    │Crop Canvas  │                                 │
    │- Display    │                                 │
    │- Edit       │                                 │
    └──────┬──────┘                                 │
           │                                        │
           ▼                                        │
    ┌─────────────┐                                 │
    │ Crop Rect   │                                 │
    │ (x,y,w,h)   │                                 │
    └──────┬──────┘                                 │
           │                                        │
           ▼                                        │
    ┌─────────────┐       ┌────────────┐           │
    │Crop Data    │──────>│  Export    │           │
    │ Dictionary  │       │  Dialog    │           │
    └─────────────┘       └─────┬──────┘           │
                                │                  │
                                ▼                  │
                         ┌──────────────┐          │
                         │Image Exporter│          │
                         │- Apply Crop  │          │
                         │- Convert     │          │
                         │- Compress    │          │
                         └──────┬───────┘          │
                                │                  │
                                ▼                  │
                         ┌──────────────┐          │
                         │  WebP Files  │──────────┘
                         │  (output/)   │
                         └──────────────┘
```

## User Workflow

```
START
  │
  ▼
┌─────────────────┐
│  Launch App     │
│  (run.bat or    │
│   python main.py)│
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Click Open PDF │◄────┐
│  (Ctrl+O)       │     │
└────────┬────────┘     │
         │              │
         ▼              │
┌─────────────────┐     │
│ Select PDF File │     │
└────────┬────────┘     │
         │              │
         ▼              │
┌─────────────────┐     │
│ PDF Loads       │     │
│ Thumbnails Show │     │
│ Page 1 Selected │     │
└────────┬────────┘     │
         │              │
         ▼              │
┌─────────────────────┐ │
│  FOR EACH PAGE:     │ │
│                     │ │
│  1. View in editor  │ │
│     ▼               │ │
│  2. Crop options:   │ │
│     • Drag edges    │ │
│     • Press T (top) │ │
│     • Press B (bot) │ │
│     ▼               │ │
│  3. Confirm:        │ │
│     • Press Enter   │ │
│     ▼               │ │
│  4. Auto-advance    │ │
│     to next page    │ │
│                     │ │
└─────────┬───────────┘ │
          │             │
          ▼             │
  ┌───────────────┐     │
  │ All pages     │     │
  │ processed?    │     │
  └───┬───────┬───┘     │
      │ NO    │ YES     │
      ├───────┘   │     │
      │           ▼     │
      │   ┌─────────────┴───┐
      │   │  Export Dialog  │
      │   │  (Ctrl+S)       │
      │   └────────┬────────┘
      │            │
      │            ▼
      │   ┌─────────────────┐
      │   │ Choose Quality: │
      │   │ • Low (70%)     │
      │   │ • Medium (85%)  │
      │   │ • High (95%)    │
      │   └────────┬────────┘
      │            │
      │            ▼
      │   ┌─────────────────┐
      │   │ Click Export    │
      │   └────────┬────────┘
      │            │
      │            ▼
      │   ┌─────────────────┐
      │   │ Images Exported │
      │   │ to folder       │
      │   └────────┬────────┘
      │            │
      │            ▼
      │   ┌─────────────────┐
      │   │ Folder Opens    │
      │   │ (optional)      │
      │   └────────┬────────┘
      │            │
      │            ▼
      └───────────>┌─────────────────┐
                   │ Process Another?│
                   │ • Yes: Open PDF │
                   │ • No: Close App │
                   └─────────────────┘
                            │
                            ▼
                          END
```

## Event Flow

```
┌──────────────────────────────────────────────────────────────┐
│                    EVENT HANDLERS                             │
└──────────────────────────────────────────────────────────────┘

USER INPUT                      HANDLER                    ACTION
    │                              │                          │
    ├─ Click Open PDF             │                          │
    │      │                       ▼                          │
    │      └──────────────> open_pdf()                        │
    │                              │                          │
    │                              ├─> Load PDF               │
    │                              ├─> Generate thumbnails    │
    │                              └─> Select page 1          │
    │                                                          │
    ├─ Click Thumbnail            │                          │
    │      │                       ▼                          │
    │      └──────────────> on_page_selected(index)           │
    │                              │                          │
    │                              ├─> Load page image        │
    │                              ├─> Load saved crop        │
    │                              └─> Update editor          │
    │                                                          │
    ├─ Drag Crop Edge             │                          │
    │      │                       ▼                          │
    │      └──────────────> mouseMoveEvent()                  │
    │                              │                          │
    │                              ├─> Calculate new rect     │
    │                              ├─> Constrain to bounds    │
    │                              ├─> Update display         │
    │                              └─> Emit crop_changed      │
    │                                                          │
    ├─ Press Enter                │                          │
    │      │                       ▼                          │
    │      └──────────────> keyPressEvent(Enter)              │
    │                              │                          │
    │                              ├─> Save crop data         │
    │                              ├─> Mark as cropped        │
    │                              └─> Select next page       │
    │                                                          │
    ├─ Press T (Quick Top)        │                          │
    │      │                       ▼                          │
    │      └──────────────> quick_crop_top()                  │
    │                              │                          │
    │                              ├─> Calculate 25% crop     │
    │                              ├─> Set crop rect          │
    │                              └─> Update display         │
    │                                                          │
    ├─ Click Export               │                          │
    │      │                       ▼                          │
    │      └──────────────> export_images()                   │
    │                              │                          │
    │                              ├─> Show dialog            │
    │                              ├─> Get settings           │
    │                              └─> Call exporter          │
    │                                     │                   │
    │                                     ▼                   │
    │                              perform_export()           │
    │                                     │                   │
    │                                     ├─> Create folder   │
    │                                     ├─> For each page:  │
    │                                     │   • Load image    │
    │                                     │   • Apply crop    │
    │                                     │   • Export WebP   │
    │                                     └─> Open folder     │
    │                                                          │
    └─────────────────────────────────────────────────────────┘
```

## Class Hierarchy

```
QApplication (PyQt6)
    │
    └─> MainWindow (QMainWindow)
            │
            ├─> ThumbnailView (QWidget)
            │       │
            │       └─> ThumbnailWidget (QFrame) [multiple]
            │
            ├─> CropEditor (QWidget)
            │       │
            │       └─> CropCanvas (QWidget)
            │
            └─> ExportDialog (QDialog)


Independent Classes:
    │
    ├─> PDFLoader
    │       └─> Uses: PyMuPDF (fitz)
    │
    └─> ImageExporter
            └─> Uses: Pillow (PIL)
```

## Signal/Slot Connections

```
ThumbnailView                    MainWindow
    │                               │
    │  page_selected(int)           │
    └──────────────────────────────>│
                                    │ on_page_selected()
                                    │
                                    ▼
                                CropEditor
                                    │
    ┌───────────────────────────────┤
    │  crop_changed(QRect)          │
    │                               │
    └──────────────────────────────>│
                                    │ on_crop_changed()
                                    │
    ┌───────────────────────────────┤
    │  crop_confirmed(QRect)        │
    │                               │
    └──────────────────────────────>│
                                    │ on_crop_confirmed()
                                    │
                                    ▼
                            Update crop_data{}
                            Mark page cropped
                            Select next page
```

## Memory Management

```
┌─────────────────────────────────────────────────────────┐
│                    MEMORY LAYOUT                         │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  PDF Document (PyMuPDF)                                  │
│  └─> Stays open during session                          │
│                                                          │
│  Page Images (Full Resolution)                          │
│  └─> Loaded on-demand per page                          │
│  └─> Previous page released                             │
│                                                          │
│  Thumbnails (200x280)                                    │
│  └─> Pre-generated and cached                           │
│  └─> Small memory footprint                             │
│                                                          │
│  Crop Data (Dictionary)                                  │
│  └─> Lightweight {page_index: QRect}                    │
│                                                          │
│  UI Widgets                                              │
│  └─> Fixed memory (independent of PDF size)             │
│                                                          │
└─────────────────────────────────────────────────────────┘

Estimated Memory Usage:
  - Application: ~50MB
  - Per Page (full): ~5-10MB
  - Per Thumbnail: ~100KB
  - 100-page PDF: ~60MB total (with caching)
```

## Performance Characteristics

```
Operation              Time Complexity    Notes
─────────────────────────────────────────────────────────
Load PDF               O(n)              n = number of pages
Generate Thumbnail     O(1) per page     Parallel possible
Display Page           O(1)              Already loaded
Crop Operation         O(1)              Just rectangle data
Export All             O(n)              n = number of pages
File I/O               O(1) per page     SSD benefits
UI Update              O(1)              Fixed widgets
```

---

**Legend:**
- `│ ▼ ─ └ ┘ ┌ ┐ ├ ┤` : Flow connectors
- `────>` : Data flow direction
- `◄────┐` : Loop back
- `[ ]` : Multiple instances

This architecture provides:
✓ Clean separation of concerns (UI/Core)
✓ Event-driven design
✓ Efficient memory usage
✓ Responsive user interface
✓ Extensible structure
