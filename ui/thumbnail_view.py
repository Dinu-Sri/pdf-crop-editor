"""
Thumbnail grid view for fast page navigation
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QScrollArea, QLabel, 
    QGridLayout, QFrame, QCheckBox, QHBoxLayout
)
from PyQt6.QtCore import Qt, pyqtSignal, QSize
from PyQt6.QtGui import QPixmap, QPainter, QColor, QFont, QKeyEvent, QIcon
import os


class ThumbnailWidget(QFrame):
    """Individual thumbnail widget"""
    
    def __init__(self, page_index, pixmap):
        super().__init__()
        self.page_index = page_index
        self.is_selected = False
        self.is_cropped = False
        self.is_checked = True  # Selected for export by default
        
        self.setFrameStyle(QFrame.Shape.Box | QFrame.Shadow.Raised)
        self.setLineWidth(2)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # Checkbox for export selection
        checkbox_layout = QHBoxLayout()
        self.checkbox = QCheckBox("Export")
        self.checkbox.setChecked(True)
        
        # Get checkmark icon path
        checkmark_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'checkmark.png')
        
        self.checkbox.setStyleSheet(f"""
            QCheckBox {{
                color: #e0e0e0;
                font-weight: bold;
                spacing: 5px;
            }}
            QCheckBox::indicator {{
                width: 20px;
                height: 20px;
            }}
            QCheckBox::indicator:unchecked {{
                background-color: #2d2d30;
                border: 2px solid #3f3f46;
                border-radius: 4px;
            }}
            QCheckBox::indicator:checked {{
                background-color: #0e7a0d;
                border: 2px solid #0e7a0d;
                border-radius: 4px;
                image: url({checkmark_path.replace(chr(92), '/')});
            }}
            QCheckBox::indicator:unchecked:hover {{
                border: 2px solid #007acc;
            }}
            QCheckBox::indicator:checked:hover {{
                background-color: #0c6b0c;
            }}
        """)
        self.checkbox.stateChanged.connect(self.on_checkbox_changed)
        checkbox_layout.addWidget(self.checkbox)
        checkbox_layout.addStretch()
        layout.addLayout(checkbox_layout)
        
        # Thumbnail image
        self.image_label = QLabel()
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.set_pixmap(pixmap)
        layout.addWidget(self.image_label)
        
        # Page number and status
        self.info_label = QLabel(f"Page {page_index + 1}")
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.info_label.setStyleSheet("font-weight: bold;")
        layout.addWidget(self.info_label)
        
        self.update_style()
        
    def set_pixmap(self, pixmap):
        """Set thumbnail image"""
        # Scale pixmap to fixed width while maintaining aspect ratio
        scaled_pixmap = pixmap.scaled(
            180, 250,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        self.image_label.setPixmap(scaled_pixmap)
        
    def set_selected(self, selected):
        """Set selection state"""
        self.is_selected = selected
        self.update_style()
        
    def set_cropped(self, cropped):
        """Mark as cropped"""
        self.is_cropped = cropped
        self.update_info()
        
    def update_preview(self, pixmap):
        """Update thumbnail preview with new image"""
        self.set_pixmap(pixmap)
        
    def update_info(self):
        """Update info label"""
        status = "✂️ Cropped" if self.is_cropped else ""
        self.info_label.setText(f"Page {self.page_index + 1} {status}")
    
    def on_checkbox_changed(self, state):
        """Handle checkbox state change"""
        self.is_checked = (state == Qt.CheckState.Checked.value)
    
    def set_checked(self, checked):
        """Set checkbox state"""
        self.is_checked = checked
        self.checkbox.setChecked(checked)
    
    def is_export_selected(self):
        """Check if page is selected for export"""
        return self.is_checked
        
    def update_style(self):
        """Update visual style based on state"""
        if self.is_selected:
            self.setStyleSheet("""
                ThumbnailWidget {
                    background-color: #2d2d30;
                    border: 3px solid #007acc;
                    border-radius: 5px;
                }
            """)
        else:
            self.setStyleSheet("""
                ThumbnailWidget {
                    background-color: #252526;
                    border: 2px solid #3f3f46;
                    border-radius: 5px;
                }
                ThumbnailWidget:hover {
                    background-color: #2d2d30;
                    border: 2px solid #007acc;
                }
            """)


class ThumbnailView(QWidget):
    """Grid view of PDF page thumbnails"""
    
    page_selected = pyqtSignal(int)  # Emitted when a page is selected
    
    def __init__(self):
        super().__init__()
        self.thumbnails = []
        self.selected_index = None
        self.columns = 2  # Number of columns in grid
        
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Apply dark theme
        self.setStyleSheet("""
            QWidget {
                background-color: #252526;
            }
            QScrollArea {
                background-color: #252526;
                border: none;
            }
            QScrollBar:vertical {
                background-color: #1e1e1e;
                width: 12px;
                border: none;
            }
            QScrollBar::handle:vertical {
                background-color: #3f3f46;
                border-radius: 6px;
                min-height: 20px;
            }
            QScrollBar::handle:vertical:hover {
                background-color: #007acc;
            }
        """)
        
        # Header
        header = QLabel("📄 Pages")
        header.setStyleSheet("""
            font-size: 12pt;
            font-weight: bold;
            padding: 10px 12px;
            background-color: #2d2d30;
            border-bottom: 2px solid #007acc;
            color: #e0e0e0;
        """)
        layout.addWidget(header)
        
        # Scroll area for thumbnails
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        
        # Container widget for grid
        self.container = QWidget()
        self.container.setStyleSheet("background-color: #252526;")
        self.grid_layout = QGridLayout(self.container)
        self.grid_layout.setSpacing(10)
        self.grid_layout.setContentsMargins(10, 10, 10, 10)
        self.grid_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        scroll_area.setWidget(self.container)
        layout.addWidget(scroll_area)
        
        # Instructions
        instructions = QLabel(
            "⌨️ Arrow keys: Navigate | Enter: Confirm | Esc: Cancel"
        )
        instructions.setWordWrap(True)
        instructions.setStyleSheet("""
            padding: 8px 10px;
            background-color: #2d2d30;
            border-top: 2px solid #3f3f46;
            font-size: 8pt;
            color: #b0b0b0;
        """)
        layout.addWidget(instructions)
        
        # Enable keyboard focus
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        
    def set_pages(self, pages):
        """Set PDF pages and create thumbnails"""
        # Clear existing thumbnails
        self.clear_thumbnails()
        
        # Create new thumbnails
        for i, page_data in enumerate(pages):
            pixmap = QPixmap.fromImage(page_data['thumbnail'])
            thumbnail = ThumbnailWidget(i, pixmap)
            
            # Connect click event
            thumbnail.mousePressEvent = lambda event, idx=i: self.select_page(idx)
            
            # Add to grid
            row = i // self.columns
            col = i % self.columns
            self.grid_layout.addWidget(thumbnail, row, col)
            
            self.thumbnails.append(thumbnail)
            
    def clear_thumbnails(self):
        """Clear all thumbnails"""
        for thumbnail in self.thumbnails:
            thumbnail.deleteLater()
        self.thumbnails.clear()
        self.selected_index = None
        
    def select_page(self, index):
        """Select a page by index"""
        if 0 <= index < len(self.thumbnails):
            # Deselect previous
            if self.selected_index is not None:
                self.thumbnails[self.selected_index].set_selected(False)
            
            # Select new
            self.selected_index = index
            self.thumbnails[index].set_selected(True)
            
            # Ensure visible in scroll area
            self.thumbnails[index].ensureVisible = lambda: None  # Widget method
            
            # Emit signal
            self.page_selected.emit(index)
            
            # Set focus for keyboard navigation
            self.setFocus()
            
    def get_selected_page(self):
        """Get currently selected page index"""
        return self.selected_index
        
    def mark_page_cropped(self, index, cropped):
        """Mark a page as cropped or not"""
        if 0 <= index < len(self.thumbnails):
            self.thumbnails[index].set_cropped(cropped)
            
    def update_page_preview(self, index, image, crop_rect):
        """Update page thumbnail with cropped preview"""
        if 0 <= index < len(self.thumbnails):
            # Apply crop to create preview
            if crop_rect:
                cropped_image = image.copy(crop_rect)
            else:
                cropped_image = image
            
            # Create thumbnail from cropped image
            from PyQt6.QtCore import Qt
            thumbnail = cropped_image.scaled(
                180, 250,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            pixmap = QPixmap.fromImage(thumbnail)
            self.thumbnails[index].update_preview(pixmap)
    
    def update_thumbnail_preview(self, index, cropped_image):
        """Update thumbnail to show cropped preview"""
        if 0 <= index < len(self.thumbnails):
            pixmap = QPixmap.fromImage(cropped_image)
            self.thumbnails[index].set_pixmap(pixmap)
            self.thumbnails[index].set_cropped(True)
    
    def select_all_for_export(self):
        """Select all pages for export"""
        for thumbnail in self.thumbnails:
            thumbnail.set_checked(True)
    
    def select_none_for_export(self):
        """Deselect all pages for export"""
        for thumbnail in self.thumbnails:
            thumbnail.set_checked(False)
    
    def get_selected_pages_for_export(self):
        """Get list of page indices selected for export"""
        return [thumb.page_index for thumb in self.thumbnails if thumb.is_export_selected()]
            
    def keyPressEvent(self, event: QKeyEvent):
        """Handle keyboard navigation"""
        if self.selected_index is None or not self.thumbnails:
            return
        
        key = event.key()
        
        if key == Qt.Key.Key_Down:
            # Move down (next row)
            new_index = self.selected_index + self.columns
            if new_index < len(self.thumbnails):
                self.select_page(new_index)
                
        elif key == Qt.Key.Key_Up:
            # Move up (previous row)
            new_index = self.selected_index - self.columns
            if new_index >= 0:
                self.select_page(new_index)
                
        elif key == Qt.Key.Key_Right:
            # Move right
            new_index = self.selected_index + 1
            if new_index < len(self.thumbnails):
                self.select_page(new_index)
                
        elif key == Qt.Key.Key_Left:
            # Move left
            new_index = self.selected_index - 1
            if new_index >= 0:
                self.select_page(new_index)
                
        elif key == Qt.Key.Key_Home:
            # First page
            self.select_page(0)
            
        elif key == Qt.Key.Key_End:
            # Last page
            self.select_page(len(self.thumbnails) - 1)
            
        elif key == Qt.Key.Key_PageDown:
            # Next page (same as right)
            new_index = self.selected_index + 1
            if new_index < len(self.thumbnails):
                self.select_page(new_index)
                
        elif key == Qt.Key.Key_PageUp:
            # Previous page (same as left)
            new_index = self.selected_index - 1
            if new_index >= 0:
                self.select_page(new_index)
        else:
            super().keyPressEvent(event)
