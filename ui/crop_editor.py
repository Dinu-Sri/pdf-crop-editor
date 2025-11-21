"""
Optimized crop editor with visual overlay and keyboard shortcuts
"""

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import Qt, QRect, QPoint, pyqtSignal, QSize
from PyQt6.QtGui import (
    QPixmap, QPainter, QColor, QPen, QImage, 
    QCursor, QKeyEvent, QWheelEvent, QMouseEvent
)


class CropCanvas(QWidget):
    """Interactive canvas for cropping with visual overlay"""
    
    crop_changed = pyqtSignal(object)  # Can be QRect or None
    
    # Crop modes
    MODE_NONE = 0
    MODE_TOP = 1
    MODE_BOTTOM = 2
    MODE_LEFT = 3
    MODE_RIGHT = 4
    MODE_ALL = 5
    
    def __init__(self):
        super().__init__()
        self.original_image = None
        self.display_pixmap = None
        self.original_size = None
        self.scale = 1.0
        
        # Crop rectangle (in image coordinates)
        self.crop_rect = None
        
        # Dragging state
        self.dragging = False
        self.drag_mode = self.MODE_NONE
        self.drag_start = None
        self.crop_start = None
        
        # Edge detection threshold (pixels)
        self.edge_threshold = 10
        
        self.setMinimumSize(600, 400)
        self.setMouseTracking(True)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        
        # Styling
        self.setStyleSheet("background-color: #1e1e1e;")
        
    def set_image(self, image: QImage, original_size: QSize, crop_rect=None):
        """Set image to display and optionally restore crop"""
        self.original_image = image
        self.original_size = original_size
        
        # Calculate scale to fit widget
        self.calculate_scale()
        
        # Create display pixmap
        self.update_display_pixmap()
        
        # Set crop rectangle
        if crop_rect:
            self.crop_rect = QRect(crop_rect)
        else:
            # Default: full image with visible crop box
            self.crop_rect = QRect(0, 0, self.original_image.width(), self.original_image.height())
            
        self.update()
        
    def calculate_scale(self):
        """Calculate scale to fit image in widget"""
        if not self.original_image:
            return
            
        widget_width = self.width() - 40
        widget_height = self.height() - 40
        
        image_width = self.original_image.width()
        image_height = self.original_image.height()
        
        scale_x = widget_width / image_width
        scale_y = widget_height / image_height
        
        self.scale = min(scale_x, scale_y, 1.0)  # Don't scale up
        
    def update_display_pixmap(self):
        """Update the display pixmap with current scale"""
        if not self.original_image:
            return
            
        scaled_width = int(self.original_image.width() * self.scale)
        scaled_height = int(self.original_image.height() * self.scale)
        
        self.display_pixmap = QPixmap.fromImage(
            self.original_image.scaled(
                scaled_width, scaled_height,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
        )
        
    def get_image_rect(self):
        """Get the rectangle where the image is displayed"""
        if not self.display_pixmap:
            return QRect()
            
        # Center the image in the widget
        x = (self.width() - self.display_pixmap.width()) // 2
        y = (self.height() - self.display_pixmap.height()) // 2
        
        return QRect(x, y, self.display_pixmap.width(), self.display_pixmap.height())
        
    def widget_to_image_coords(self, point: QPoint):
        """Convert widget coordinates to image coordinates"""
        image_rect = self.get_image_rect()
        
        # Relative position in display image
        rel_x = point.x() - image_rect.x()
        rel_y = point.y() - image_rect.y()
        
        # Scale to original image coordinates
        img_x = int(rel_x / self.scale)
        img_y = int(rel_y / self.scale)
        
        return QPoint(img_x, img_y)
        
    def image_to_widget_coords(self, point: QPoint):
        """Convert image coordinates to widget coordinates"""
        image_rect = self.get_image_rect()
        
        # Scale from original image coordinates
        rel_x = int(point.x() * self.scale)
        rel_y = int(point.y() * self.scale)
        
        # Add image offset
        widget_x = rel_x + image_rect.x()
        widget_y = rel_y + image_rect.y()
        
        return QPoint(widget_x, widget_y)
        
    def get_crop_rect_widget(self):
        """Get crop rectangle in widget coordinates"""
        if not self.crop_rect or not self.original_image:
            # Return full image rect if no crop
            return self.get_image_rect()
            
        # Convert crop rectangle to widget coordinates
        top_left = self.image_to_widget_coords(self.crop_rect.topLeft())
        bottom_right = self.image_to_widget_coords(self.crop_rect.bottomRight())
        
        return QRect(top_left, bottom_right)
        
    def detect_edge(self, pos: QPoint):
        """Detect which edge of crop rectangle is near the cursor"""
        if not self.crop_rect:
            return self.MODE_ALL
            
        crop_widget = self.get_crop_rect_widget()
        threshold = self.edge_threshold
        
        # Check edges
        near_top = abs(pos.y() - crop_widget.top()) < threshold
        near_bottom = abs(pos.y() - crop_widget.bottom()) < threshold
        near_left = abs(pos.x() - crop_widget.left()) < threshold
        near_right = abs(pos.x() - crop_widget.right()) < threshold
        
        # Inside crop area
        inside = crop_widget.contains(pos)
        
        if near_top:
            return self.MODE_TOP
        elif near_bottom:
            return self.MODE_BOTTOM
        elif near_left and inside:
            return self.MODE_LEFT
        elif near_right and inside:
            return self.MODE_RIGHT
        elif inside:
            return self.MODE_ALL
        else:
            return self.MODE_NONE
            
    def update_cursor(self, mode):
        """Update cursor based on drag mode"""
        if mode == self.MODE_TOP or mode == self.MODE_BOTTOM:
            self.setCursor(Qt.CursorShape.SizeVerCursor)
        elif mode == self.MODE_LEFT or mode == self.MODE_RIGHT:
            self.setCursor(Qt.CursorShape.SizeHorCursor)
        elif mode == self.MODE_ALL:
            self.setCursor(Qt.CursorShape.SizeAllCursor)
        else:
            self.setCursor(Qt.CursorShape.ArrowCursor)
            
    def mousePressEvent(self, event: QMouseEvent):
        """Handle mouse press"""
        if event.button() == Qt.MouseButton.LeftButton:
            image_rect = self.get_image_rect()
            
            if image_rect.contains(event.pos()):
                self.drag_mode = self.detect_edge(event.pos())
                self.dragging = True
                self.drag_start = event.pos()
                
                # Initialize crop rect if needed
                if self.crop_rect is None:
                    img_point = self.widget_to_image_coords(event.pos())
                    self.crop_rect = QRect(
                        0, img_point.y(),
                        self.original_image.width(), 1
                    )
                    
                self.crop_start = QRect(self.crop_rect)
                
    def mouseMoveEvent(self, event: QMouseEvent):
        """Handle mouse move"""
        if self.dragging:
            delta = event.pos() - self.drag_start
            
            # Convert delta to image coordinates
            delta_img_x = int(delta.x() / self.scale)
            delta_img_y = int(delta.y() / self.scale)
            
            new_rect = QRect(self.crop_start)
            
            if self.drag_mode == self.MODE_TOP:
                new_rect.setTop(self.crop_start.top() + delta_img_y)
            elif self.drag_mode == self.MODE_BOTTOM:
                new_rect.setBottom(self.crop_start.bottom() + delta_img_y)
            elif self.drag_mode == self.MODE_LEFT:
                new_rect.setLeft(self.crop_start.left() + delta_img_x)
            elif self.drag_mode == self.MODE_RIGHT:
                new_rect.setRight(self.crop_start.right() + delta_img_x)
            elif self.drag_mode == self.MODE_ALL:
                new_rect.translate(delta_img_x, delta_img_y)
                
            # Constrain to image bounds
            image_rect = QRect(0, 0, self.original_image.width(), self.original_image.height())
            
            if new_rect.top() < 0:
                new_rect.setTop(0)
            if new_rect.bottom() > image_rect.bottom():
                new_rect.setBottom(image_rect.bottom())
            if new_rect.left() < 0:
                new_rect.setLeft(0)
            if new_rect.right() > image_rect.right():
                new_rect.setRight(image_rect.right())
                
            # Ensure minimum size
            if new_rect.height() < 10:
                return
            if new_rect.width() < 10:
                return
                
            self.crop_rect = new_rect
            self.update()
            self.crop_changed.emit(self.crop_rect)
        else:
            # Update cursor based on position
            mode = self.detect_edge(event.pos())
            self.update_cursor(mode)
            
    def mouseReleaseEvent(self, event: QMouseEvent):
        """Handle mouse release"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.dragging = False
            self.drag_mode = self.MODE_NONE
            
    def paintEvent(self, event):
        """Paint the canvas"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        
        if not self.display_pixmap:
            return
            
        # Draw image
        image_rect = self.get_image_rect()
        painter.drawPixmap(image_rect, self.display_pixmap)
        
        # Draw crop overlay
        if self.crop_rect:
            crop_widget = self.get_crop_rect_widget()
            
            # Draw darkened areas outside crop
            painter.fillRect(
                image_rect.x(), image_rect.y(),
                image_rect.width(), crop_widget.top() - image_rect.y(),
                QColor(0, 0, 0, 150)
            )
            
            painter.fillRect(
                image_rect.x(), crop_widget.bottom(),
                image_rect.width(), image_rect.bottom() - crop_widget.bottom(),
                QColor(0, 0, 0, 150)
            )
            
            painter.fillRect(
                image_rect.x(), crop_widget.top(),
                crop_widget.left() - image_rect.x(), crop_widget.height(),
                QColor(0, 0, 0, 150)
            )
            
            painter.fillRect(
                crop_widget.right(), crop_widget.top(),
                image_rect.right() - crop_widget.right(), crop_widget.height(),
                QColor(0, 0, 0, 150)
            )
            
            # Draw crop rectangle border
            pen = QPen(QColor(66, 165, 245), 2, Qt.PenStyle.SolidLine)
            painter.setPen(pen)
            painter.drawRect(crop_widget)
            
            # Draw corner handles
            handle_size = 8
            painter.setBrush(QColor(66, 165, 245))
            
            corners = [
                crop_widget.topLeft(),
                crop_widget.topRight(),
                crop_widget.bottomLeft(),
                crop_widget.bottomRight()
            ]
            
            for corner in corners:
                painter.drawRect(
                    corner.x() - handle_size // 2,
                    corner.y() - handle_size // 2,
                    handle_size, handle_size
                )
                
            # Draw edge handles
            mid_top = QPoint(crop_widget.center().x(), crop_widget.top())
            mid_bottom = QPoint(crop_widget.center().x(), crop_widget.bottom())
            mid_left = QPoint(crop_widget.left(), crop_widget.center().y())
            mid_right = QPoint(crop_widget.right(), crop_widget.center().y())
            
            for mid in [mid_top, mid_bottom, mid_left, mid_right]:
                painter.drawRect(
                    mid.x() - handle_size // 2,
                    mid.y() - handle_size // 2,
                    handle_size, handle_size
                )
                
    def resizeEvent(self, event):
        """Handle widget resize"""
        if self.original_image:
            self.calculate_scale()
            self.update_display_pixmap()
        super().resizeEvent(event)
        
    def get_crop_rect(self):
        """Get current crop rectangle"""
        return self.crop_rect
        
    def reset_crop(self):
        """Reset crop to full image"""
        self.crop_rect = None
        self.update()
        if self.original_image:
            # Emit full image rect instead of None
            full_rect = QRect(0, 0, self.original_image.width(), self.original_image.height())
            self.crop_changed.emit(full_rect)
        else:
            self.crop_changed.emit(QRect())


class CropEditor(QWidget):
    """Crop editor widget with canvas and controls"""
    
    crop_changed = pyqtSignal(object)  # QRect or None
    crop_confirmed = pyqtSignal(object)  # QRect or None
    
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        
        # Apply dark theme
        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
            }
        """)
        
        # Header with instructions
        header_widget = QWidget()
        header_widget.setFixedHeight(40)
        header_widget.setStyleSheet("""
            QWidget {
                background-color: #2d2d30;
                border-bottom: 2px solid #007acc;
            }
            QPushButton {
                background-color: #0e7a0d;
                color: white;
                border: none;
                padding: 6px 12px;
                border-radius: 4px;
                font-weight: 500;
                min-width: 85px;
                font-size: 9pt;
            }
            QPushButton:hover {
                background-color: #0c6b0c;
            }
        """)
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(10, 0, 10, 0)
        
        title = QLabel("✂️ Crop Editor")
        title.setStyleSheet("""
            font-size: 11pt;
            font-weight: bold;
            color: #e0e0e0;
        """)
        header_layout.addWidget(title)
        
        header_layout.addStretch()
        
        # Quick crop buttons
        self.crop_top_btn = QPushButton("⬇ Top")
        self.crop_top_btn.setToolTip("Quick crop from top (T)")
        self.crop_top_btn.clicked.connect(self.quick_crop_top)
        
        self.crop_bottom_btn = QPushButton("⬆ Bottom")
        self.crop_bottom_btn.setToolTip("Quick crop from bottom (B)")
        self.crop_bottom_btn.clicked.connect(self.quick_crop_bottom)
        
        self.crop_left_btn = QPushButton("⬅ Left")
        self.crop_left_btn.setToolTip("Quick crop from left (L)")
        self.crop_left_btn.clicked.connect(self.quick_crop_left)
        
        self.crop_right_btn = QPushButton("➡ Right")
        self.crop_right_btn.setToolTip("Quick crop from right (R)")
        self.crop_right_btn.clicked.connect(self.quick_crop_right)
        
        header_layout.addWidget(self.crop_top_btn)
        header_layout.addWidget(self.crop_bottom_btn)
        header_layout.addWidget(self.crop_left_btn)
        header_layout.addWidget(self.crop_right_btn)
        
        layout.addWidget(header_widget)
        
        # Canvas
        self.canvas = CropCanvas()
        self.canvas.crop_changed.connect(self.on_crop_changed)
        layout.addWidget(self.canvas)
        
        # Instructions bar
        instructions_widget = QWidget()
        instructions_widget.setFixedHeight(28)
        instructions_widget.setStyleSheet("""
            QWidget {
                background-color: #2d2d30;
                border-top: 2px solid #3f3f46;
            }
        """)
        instructions_layout = QHBoxLayout(instructions_widget)
        instructions_layout.setContentsMargins(10, 0, 10, 0)
        
        instructions = QLabel("🖱️ Drag edges | ⌨️ T: Top | B: Bottom | L: Left | R: Right | Enter: Next | Esc: Reset")
        instructions.setStyleSheet("""
            color: #b0b0b0;
            font-size: 8pt;
        """)
        instructions_layout.addWidget(instructions)
        layout.addWidget(instructions_widget)
        
    def set_image(self, image: QImage, original_size: QSize, crop_rect=None):
        """Set image and optional crop"""
        self.canvas.set_image(image, original_size, crop_rect)
        
    def on_crop_changed(self, crop_rect):
        """Handle crop changes"""
        self.crop_changed.emit(crop_rect)
        
    def get_crop_rect(self):
        """Get current crop rectangle"""
        return self.canvas.get_crop_rect()
        
    def reset_crop(self):
        """Reset crop"""
        self.canvas.reset_crop()
        
    def quick_crop_top(self):
        """Quick crop from top (25% of image)"""
        if not self.canvas.original_image:
            return
            
        height = self.canvas.original_image.height()
        crop_amount = int(height * 0.25)
        
        crop_rect = QRect(
            0, crop_amount,
            self.canvas.original_image.width(),
            height - crop_amount
        )
        
        self.canvas.crop_rect = crop_rect
        self.canvas.update()
        self.crop_changed.emit(crop_rect)
        
    def quick_crop_bottom(self):
        """Quick crop from bottom (25% of image)"""
        if not self.canvas.original_image:
            return
            
        height = self.canvas.original_image.height()
        crop_amount = int(height * 0.25)
        
        crop_rect = QRect(
            0, 0,
            self.canvas.original_image.width(),
            height - crop_amount
        )
        
        self.canvas.crop_rect = crop_rect
        self.canvas.update()
        self.crop_changed.emit(crop_rect)
        
    def quick_crop_left(self):
        """Quick crop from left (25% of image)"""
        if not self.canvas.original_image:
            return
            
        width = self.canvas.original_image.width()
        crop_amount = int(width * 0.25)
        
        crop_rect = QRect(
            crop_amount, 0,
            width - crop_amount,
            self.canvas.original_image.height()
        )
        
        self.canvas.crop_rect = crop_rect
        self.canvas.update()
        self.crop_changed.emit(crop_rect)
        
    def quick_crop_right(self):
        """Quick crop from right (25% of image)"""
        if not self.canvas.original_image:
            return
            
        width = self.canvas.original_image.width()
        crop_amount = int(width * 0.25)
        
        crop_rect = QRect(
            0, 0,
            width - crop_amount,
            self.canvas.original_image.height()
        )
        
        self.canvas.crop_rect = crop_rect
        self.canvas.update()
        self.crop_changed.emit(crop_rect)
        
    def keyPressEvent(self, event: QKeyEvent):
        """Handle keyboard shortcuts"""
        key = event.key()
        
        if key == Qt.Key.Key_Return or key == Qt.Key.Key_Enter:
            # Confirm crop and move to next page
            self.crop_confirmed.emit(self.get_crop_rect())
            
        elif key == Qt.Key.Key_Escape:
            # Reset crop
            self.reset_crop()
            
        elif key == Qt.Key.Key_T:
            # Quick crop top
            self.quick_crop_top()
            
        elif key == Qt.Key.Key_B:
            # Quick crop bottom
            self.quick_crop_bottom()
            
        elif key == Qt.Key.Key_L:
            # Quick crop left
            self.quick_crop_left()
            
        elif key == Qt.Key.Key_R:
            # Quick crop right
            self.quick_crop_right()
            
        else:
            super().keyPressEvent(event)
