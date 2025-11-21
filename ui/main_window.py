"""
Main application window with PDF loading and workflow management
"""

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QFileDialog, QLabel, QStatusBar,
    QSplitter, QMessageBox
)
from PyQt6.QtCore import Qt, QSettings
from PyQt6.QtGui import QKeySequence, QShortcut
import os
from pathlib import Path

from ui.thumbnail_view import ThumbnailView
from ui.crop_editor import CropEditor
from ui.export_dialog import ExportDialog
from core.pdf_loader import PDFLoader
from PyQt6.QtGui import QIcon


class MainWindow(QMainWindow):
    """Main application window"""
    
    def __init__(self):
        super().__init__()
        self.pdf_loader = PDFLoader()
        self.current_pdf_path = None
        self.crop_data = {}  # Store crop rectangles for each page
        
        self.init_ui()
        self.setup_shortcuts()
        self.load_settings()
        
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("PDF Crop Editor - Fast Workflow Tool")
        self.setGeometry(100, 100, 1600, 900)
        
        # Set application icon
        icon_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'app_icon.ico')
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        
        # Apply dark theme styling
        self.setStyleSheet("""
            QMainWindow {
                background-color: #1e1e1e;
            }
            QMainWindow::separator {
                width: 0px;
                height: 0px;
            }
            QWidget {
                background-color: #1e1e1e;
                color: #e0e0e0;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QPushButton {
                background-color: #2d2d30;
                color: #e0e0e0;
                border: 1px solid #3f3f46;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: 500;
                min-width: 100px;
            }
            QPushButton:hover {
                background-color: #3e3e42;
                border: 1px solid #007acc;
            }
            QPushButton:pressed {
                background-color: #007acc;
            }
            QPushButton:disabled {
                background-color: #2d2d30;
                color: #666666;
                border: 1px solid #3f3f46;
            }
            QLabel {
                color: #e0e0e0;
            }
            QStatusBar {
                background-color: #007acc;
                color: white;
                font-weight: 500;
                padding: 4px;
            }
            QSplitter::handle {
                background-color: #3f3f46;
                width: 2px;
            }
        """)
        
        # Central widget
        central_widget = QWidget()
        central_widget.setContentsMargins(0, 0, 0, 0)
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Top toolbar with dark theme
        toolbar_widget = QWidget()
        toolbar_widget.setFixedHeight(45)
        toolbar_widget.setStyleSheet("""
            QWidget {
                background-color: #2d2d30;
                border-bottom: 2px solid #007acc;
            }
        """)
        toolbar_layout = QHBoxLayout(toolbar_widget)
        toolbar_layout.setContentsMargins(10, 0, 10, 0)
        toolbar_layout.setSpacing(8)
        
        # Open PDF button
        self.open_btn = QPushButton("📂 Open PDF")
        self.open_btn.clicked.connect(self.open_pdf)
        self.open_btn.setToolTip("Open PDF file (Ctrl+O)")
        self.open_btn.setStyleSheet("""
            QPushButton {
                background-color: #007acc;
                color: white;
                border: none;
                padding: 8px 16px;
                font-weight: bold;
                min-width: 100px;
                font-size: 10pt;
            }
            QPushButton:hover {
                background-color: #005a9e;
            }
        """)
        
        # Export button
        self.save_btn = QPushButton("💾 Export as Images")
        self.save_btn.clicked.connect(self.export_images)
        self.save_btn.setEnabled(False)
        self.save_btn.setToolTip("Export all pages as images (Ctrl+S)")
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #0e7a0d;
                color: white;
                border: none;
                padding: 8px 16px;
                font-weight: bold;
                min-width: 100px;
                font-size: 10pt;
            }
            QPushButton:hover:enabled {
                background-color: #0c6b0c;
            }
            QPushButton:disabled {
                background-color: #2d2d30;
                color: #666666;
            }
        """)
        
        # Reset buttons
        self.reset_btn = QPushButton("↺ Reset Crop")
        self.reset_btn.clicked.connect(self.reset_current_crop)
        self.reset_btn.setEnabled(False)
        self.reset_btn.setToolTip("Reset current page crop (Ctrl+R)")
        self.reset_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 14px;
                font-size: 10pt;
                min-width: 90px;
            }
        """)
        
        self.reset_all_btn = QPushButton("↻ Reset All")
        self.reset_all_btn.clicked.connect(self.reset_all_crops)
        self.reset_all_btn.setEnabled(False)
        self.reset_all_btn.setToolTip("Reset all crops (Ctrl+Shift+R)")
        self.reset_all_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 14px;
                font-size: 10pt;
                min-width: 90px;
            }
        """)
        
        # Selection buttons
        self.select_all_btn = QPushButton("☑ Select All")
        self.select_all_btn.clicked.connect(self.select_all_pages)
        self.select_all_btn.setEnabled(False)
        self.select_all_btn.setToolTip("Select all pages for export")
        self.select_all_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 14px;
                font-size: 10pt;
                min-width: 90px;
            }
        """)
        
        self.select_none_btn = QPushButton("☐ Select None")
        self.select_none_btn.clicked.connect(self.select_no_pages)
        self.select_none_btn.setEnabled(False)
        self.select_none_btn.setToolTip("Deselect all pages")
        self.select_none_btn.setStyleSheet("""
            QPushButton {
                padding: 8px 14px;
                font-size: 10pt;
                min-width: 90px;
            }
        """)
        
        # PDF info label
        self.pdf_info_label = QLabel("No PDF loaded")
        self.pdf_info_label.setStyleSheet("""
            QLabel {
                color: #e0e0e0;
                font-weight: bold;
                font-size: 10pt;
                padding: 0px 10px;
            }
        """)
        
        toolbar_layout.addWidget(self.open_btn)
        toolbar_layout.addWidget(self.save_btn)
        toolbar_layout.addSpacing(15)
        toolbar_layout.addWidget(self.reset_btn)
        toolbar_layout.addWidget(self.reset_all_btn)
        toolbar_layout.addSpacing(15)
        toolbar_layout.addWidget(self.select_all_btn)
        toolbar_layout.addWidget(self.select_none_btn)
        toolbar_layout.addStretch()
        toolbar_layout.addWidget(self.pdf_info_label)
        
        main_layout.addWidget(toolbar_widget)
        
        # Splitter for thumbnail view and crop editor
        splitter = QSplitter(Qt.Orientation.Horizontal)
        splitter.setHandleWidth(2)
        
        # Thumbnail view (left side)
        self.thumbnail_view = ThumbnailView()
        self.thumbnail_view.page_selected.connect(self.on_page_selected)
        splitter.addWidget(self.thumbnail_view)
        
        # Crop editor (right side)
        self.crop_editor = CropEditor()
        self.crop_editor.crop_changed.connect(self.on_crop_changed)
        self.crop_editor.crop_confirmed.connect(self.on_crop_confirmed)
        splitter.addWidget(self.crop_editor)
        
        # Set initial splitter sizes (25% thumbnails, 75% editor)
        splitter.setSizes([350, 1250])
        
        main_layout.addWidget(splitter)
        
        # Status bar with credit
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        status_text = "Ready - Open a PDF to start  |  Made by Dr. Dinu Sri Madusanka"
        self.status_bar.showMessage(status_text)
        
    def setup_shortcuts(self):
        """Setup keyboard shortcuts for fast workflow"""
        # Open PDF
        QShortcut(QKeySequence("Ctrl+O"), self).activated.connect(self.open_pdf)
        
        # Save/Export
        QShortcut(QKeySequence("Ctrl+S"), self).activated.connect(self.export_images)
        
        # Reset crop
        QShortcut(QKeySequence("Ctrl+R"), self).activated.connect(self.reset_current_crop)
        
        # Reset all crops
        QShortcut(QKeySequence("Ctrl+Shift+R"), self).activated.connect(self.reset_all_crops)
        
        # Navigation shortcuts are handled in thumbnail_view
        
    def open_pdf(self):
        """Open a PDF file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open PDF File",
            "",
            "PDF Files (*.pdf);;All Files (*.*)"
        )
        
        if file_path:
            self.load_pdf(file_path)
            
    def load_pdf(self, file_path):
        """Load PDF and display thumbnails"""
        self.status_bar.showMessage(f"Loading {os.path.basename(file_path)}...")
        
        try:
            # Load PDF
            pages = self.pdf_loader.load_pdf(file_path)
            
            if not pages:
                QMessageBox.warning(self, "Error", "Failed to load PDF or PDF is empty")
                return
            
            self.current_pdf_path = file_path
            self.crop_data = {}  # Reset crop data
            
            # Update UI
            self.thumbnail_view.set_pages(pages)
            self.pdf_info_label.setText(
                f"📄 {os.path.basename(file_path)} - {len(pages)} pages"
            )
            
            # Enable buttons
            self.save_btn.setEnabled(True)
            self.reset_btn.setEnabled(True)
            self.reset_all_btn.setEnabled(True)
            self.select_all_btn.setEnabled(True)
            self.select_none_btn.setEnabled(True)
            
            # Select first page
            if pages:
                self.thumbnail_view.select_page(0)
            
            self.status_bar.showMessage(f"Loaded {len(pages)} pages", 3000)
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load PDF:\n{str(e)}")
            self.status_bar.showMessage("Failed to load PDF")
            
    def on_page_selected(self, page_index):
        """Handle page selection from thumbnail view"""
        page_data = self.pdf_loader.get_page(page_index)
        
        if page_data:
            # Load existing crop if available
            crop_rect = self.crop_data.get(page_index)
            self.crop_editor.set_image(page_data['image'], page_data['size'], crop_rect)
            
            # Update status
            crop_status = "✂️ Cropped" if page_index in self.crop_data else "⬜ No crop"
            self.status_bar.showMessage(
                f"Page {page_index + 1}/{len(self.pdf_loader.pages)} - {crop_status}"
            )
            
    def on_crop_changed(self, crop_rect):
        """Handle crop rectangle changes (live preview)"""
        pass  # Can be used for real-time feedback
        
    def on_crop_confirmed(self, crop_rect):
        """Handle crop confirmation (Enter key pressed)"""
        current_page = self.thumbnail_view.get_selected_page()
        
        if current_page is not None:
            # Store crop data
            if crop_rect:
                self.crop_data[current_page] = crop_rect
            elif current_page in self.crop_data:
                del self.crop_data[current_page]
            
            # Update thumbnail to show it's cropped
            self.thumbnail_view.mark_page_cropped(current_page, crop_rect is not None)
            
            # Update thumbnail preview with cropped image
            page_data = self.pdf_loader.get_page(current_page)
            if page_data:
                self.thumbnail_view.update_page_preview(
                    current_page, 
                    page_data['image'], 
                    crop_rect
                )
            
            # Move to next page
            total_pages = len(self.pdf_loader.pages)
            if current_page < total_pages - 1:
                self.thumbnail_view.select_page(current_page + 1)
            else:
                self.status_bar.showMessage("All pages processed! Ready to export.", 3000)
                
    def reset_current_crop(self):
        """Reset crop for current page"""
        current_page = self.thumbnail_view.get_selected_page()
        
        if current_page is not None:
            if current_page in self.crop_data:
                del self.crop_data[current_page]
            
            self.crop_editor.reset_crop()
            self.thumbnail_view.mark_page_cropped(current_page, False)
            
            # Update thumbnail preview to original
            page_data = self.pdf_loader.get_page(current_page)
            if page_data:
                self.thumbnail_view.update_page_preview(
                    current_page, 
                    page_data['image'], 
                    None
                )
            
            self.status_bar.showMessage("Crop reset", 2000)
            
    def reset_all_crops(self):
        """Reset all crops"""
        reply = QMessageBox.question(
            self,
            "Reset All Crops",
            "Are you sure you want to reset all crops?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.crop_data.clear()
            self.crop_editor.reset_crop()
            
            # Restore all original thumbnails
            for i in range(len(self.pdf_loader.pages)):
                self.thumbnail_view.mark_page_cropped(i, False)
                page_data = self.pdf_loader.get_page(i)
                if page_data:
                    self.thumbnail_view.update_page_preview(
                        i, 
                        page_data['image'], 
                        None
                    )
            
            self.status_bar.showMessage("All crops reset", 2000)
    
    def select_all_pages(self):
        """Select all pages for export"""
        self.thumbnail_view.select_all_for_export()
        self.status_bar.showMessage("All pages selected for export", 2000)
    
    def select_no_pages(self):
        """Deselect all pages"""
        self.thumbnail_view.select_none_for_export()
        self.status_bar.showMessage("All pages deselected", 2000)
            
    def export_images(self):
        """Export pages as WebP images"""
        if not self.current_pdf_path:
            return
        
        # Show export dialog
        dialog = ExportDialog(self, len(self.pdf_loader.pages), len(self.crop_data))
        
        if dialog.exec():
            settings = dialog.get_settings()
            self.perform_export(settings)
            
    def perform_export(self, settings):
        """Perform the actual export operation"""
        from core.image_exporter import ImageExporter
        from PyQt6.QtWidgets import QProgressDialog
        import os
        
        try:
            # Create output directory
            pdf_name = Path(self.current_pdf_path).stem
            output_dir = Path(self.current_pdf_path).parent / pdf_name
            output_dir.mkdir(exist_ok=True)
            
            # Initialize exporter
            exporter = ImageExporter()
            
            # Get format extension
            format_ext = 'jpg' if settings['format'] == 'jpeg' else 'webp'
            
            # Get selected pages for export
            selected_pages = self.thumbnail_view.get_selected_pages_for_export()
            
            if not selected_pages:
                QMessageBox.warning(
                    self,
                    "No Pages Selected",
                    "Please select at least one page to export."
                )
                return
            
            # Export each selected page
            total_pages = len(selected_pages)
            
            # Create progress dialog
            progress = QProgressDialog(
                "Exporting images...", "Cancel", 0, total_pages, self
            )
            progress.setWindowTitle("Export Progress")
            progress.setWindowModality(Qt.WindowModality.WindowModal)
            progress.setMinimumDuration(0)
            progress.setAutoClose(True)
            progress.setStyleSheet("""
                QProgressDialog {
                    background-color: #1e1e1e;
                    color: #e0e0e0;
                }
                QProgressBar {
                    border: 2px solid #3f3f46;
                    border-radius: 5px;
                    text-align: center;
                    background-color: #2d2d30;
                    color: #e0e0e0;
                }
                QProgressBar::chunk {
                    background-color: #007acc;
                    border-radius: 3px;
                }
                QPushButton {
                    background-color: #2d2d30;
                    color: #e0e0e0;
                    border: 1px solid #3f3f46;
                    padding: 5px 15px;
                    border-radius: 3px;
                }
                QPushButton:hover {
                    background-color: #3e3e42;
                    border: 1px solid #007acc;
                }
            """)
            
            for idx, page_num in enumerate(selected_pages):
                if progress.wasCanceled():
                    self.status_bar.showMessage("Export cancelled", 3000)
                    return
                    
                page_data = self.pdf_loader.get_page(page_num)
                crop_rect = self.crop_data.get(page_num)
                
                # Create filename
                filename = f"{pdf_name}_{page_num+1:02d}.{format_ext}"
                output_path = output_dir / filename
                
                # Update progress
                progress.setValue(idx)
                progress.setLabelText(f"Exporting page {page_num+1} ({idx+1} of {total_pages})...")
                
                # Export
                exporter.export_page(
                    page_data['image'],
                    output_path,
                    crop_rect,
                    settings['quality'],
                    settings['format']
                )
            
            progress.setValue(total_pages)
            
            # Open folder if requested
            if settings.get('open_folder', False):
                os.startfile(output_dir)
            
            # Show completion message
            QMessageBox.information(
                self,
                "Export Complete",
                f"Successfully exported {total_pages} pages to:\n{output_dir}"
            )
            
            self.status_bar.showMessage(
                f"Export complete - {total_pages} pages saved", 5000
            )
            
            # Open output folder
            if settings.get('open_folder', True):
                os.startfile(output_dir)
                
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export:\n{str(e)}")
            self.status_bar.showMessage("Export failed")
            
    def load_settings(self):
        """Load application settings"""
        settings = QSettings()
        geometry = settings.value("geometry")
        if geometry:
            self.restoreGeometry(geometry)
            
    def closeEvent(self, event):
        """Save settings on close"""
        settings = QSettings()
        settings.setValue("geometry", self.saveGeometry())
        event.accept()
