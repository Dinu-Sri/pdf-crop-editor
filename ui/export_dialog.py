"""
Export settings dialog
"""

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QSpinBox, QCheckBox, QGroupBox,
    QRadioButton, QButtonGroup
)
from PyQt6.QtCore import Qt


class ExportDialog(QDialog):
    """Dialog for export settings"""
    
    def __init__(self, parent=None, total_pages=0, cropped_pages=0):
        super().__init__(parent)
        self.total_pages = total_pages
        self.cropped_pages = cropped_pages
        
        self.init_ui()
        
    def init_ui(self):
        """Initialize UI"""
        self.setWindowTitle("Export Settings")
        self.setModal(True)
        self.resize(450, 400)
        
        # Apply dark theme
        self.setStyleSheet("""
            QDialog {
                background-color: #1e1e1e;
                color: #e0e0e0;
            }
            QLabel {
                color: #e0e0e0;
            }
            QGroupBox {
                color: #e0e0e0;
                border: 2px solid #3f3f46;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                font-weight: bold;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QPushButton {
                background-color: #2d2d30;
                color: #e0e0e0;
                border: 1px solid #3f3f46;
                padding: 8px 16px;
                border-radius: 4px;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #3e3e42;
                border: 1px solid #007acc;
            }
            QSpinBox {
                background-color: #2d2d30;
                color: #e0e0e0;
                border: 1px solid #3f3f46;
                padding: 5px;
                border-radius: 3px;
            }
            QCheckBox {
                color: #e0e0e0;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border: 1px solid #3f3f46;
                border-radius: 3px;
                background-color: #2d2d30;
            }
            QCheckBox::indicator:checked {
                background-color: #007acc;
                border: 1px solid #007acc;
            }
        """)
        
        layout = QVBoxLayout(self)
        
        # Title
        title = QLabel("📤 Export to WebP Images")
        title.setStyleSheet("font-size: 14pt; font-weight: bold; padding: 10px; color: #e0e0e0;")
        layout.addWidget(title)
        
        # Info
        info_text = f"Total pages: {self.total_pages}\n"
        info_text += f"Cropped pages: {self.cropped_pages}\n"
        info_text += f"Uncropped pages: {self.total_pages - self.cropped_pages}"
        
        info_label = QLabel(info_text)
        info_label.setStyleSheet("""
            background-color: #2d2d30;
            padding: 10px;
            border-radius: 5px;
            border: 2px solid #007acc;
            color: #e0e0e0;
        """)
        layout.addWidget(info_label)
        
        # Format selection
        format_group = QGroupBox("Export Format")
        format_layout = QVBoxLayout()
        
        self.format_group_btn = QButtonGroup(self)
        
        self.webp_radio = QRadioButton("WebP (smaller file size, modern format)")
        self.webp_radio.setChecked(True)
        self.format_group_btn.addButton(self.webp_radio)
        
        self.jpeg_radio = QRadioButton("JPEG (universal compatibility)")
        self.format_group_btn.addButton(self.jpeg_radio)
        
        format_layout.addWidget(self.webp_radio)
        format_layout.addWidget(self.jpeg_radio)
        format_group.setLayout(format_layout)
        layout.addWidget(format_group)
        
        # Quality settings
        quality_group = QGroupBox("Image Quality")
        quality_layout = QVBoxLayout()
        
        quality_desc = QLabel("Quality (higher = better quality, larger file)")
        quality_desc.setStyleSheet("font-size: 9pt; color: #666;")
        quality_layout.addWidget(quality_desc)
        
        quality_control_layout = QHBoxLayout()
        quality_label = QLabel("Quality:")
        self.quality_spin = QSpinBox()
        self.quality_spin.setRange(1, 100)
        self.quality_spin.setValue(85)
        self.quality_spin.setSuffix("%")
        self.quality_spin.setToolTip("Recommended: 80-95 for good balance")
        
        quality_control_layout.addWidget(quality_label)
        quality_control_layout.addWidget(self.quality_spin)
        quality_control_layout.addStretch()
        
        # Quality presets
        preset_layout = QHBoxLayout()
        
        low_btn = QPushButton("Low (70)")
        low_btn.clicked.connect(lambda: self.quality_spin.setValue(70))
        
        medium_btn = QPushButton("Medium (85)")
        medium_btn.clicked.connect(lambda: self.quality_spin.setValue(85))
        
        high_btn = QPushButton("High (95)")
        high_btn.clicked.connect(lambda: self.quality_spin.setValue(95))
        
        preset_layout.addWidget(QLabel("Presets:"))
        preset_layout.addWidget(low_btn)
        preset_layout.addWidget(medium_btn)
        preset_layout.addWidget(high_btn)
        preset_layout.addStretch()
        
        quality_layout.addLayout(quality_control_layout)
        quality_layout.addLayout(preset_layout)
        quality_group.setLayout(quality_layout)
        
        layout.addWidget(quality_group)
        
        # Output options
        output_group = QGroupBox("Output Options")
        output_layout = QVBoxLayout()
        
        self.open_folder_check = QCheckBox("Open output folder after export")
        self.open_folder_check.setChecked(True)
        output_layout.addWidget(self.open_folder_check)
        
        # File naming info
        naming_info = QLabel(
            "Files will be named: <pdf_name>_01.webp (or .jpg), etc.\n"
            "Saved to folder: <pdf_name>/ (next to the PDF file)"
        )
        naming_info.setStyleSheet("""
            font-size: 9pt;
            color: #666;
            padding: 10px;
            background-color: #f5f5f5;
            border-radius: 3px;
        """)
        output_layout.addWidget(naming_info)
        
        output_group.setLayout(output_layout)
        layout.addWidget(output_group)
        
        layout.addStretch()
        
        # Buttons
        button_layout = QHBoxLayout()
        
        self.export_btn = QPushButton("✅ Export")
        self.export_btn.setDefault(True)
        self.export_btn.clicked.connect(self.accept)
        self.export_btn.setStyleSheet("""
            QPushButton {
                background-color: #0e7a0d;
                color: white;
                font-weight: bold;
                padding: 10px 20px;
                font-size: 11pt;
                border: none;
            }
            QPushButton:hover {
                background-color: #0c6b0c;
            }
        """)
        
        self.cancel_btn = QPushButton("Cancel")
        self.cancel_btn.clicked.connect(self.reject)
        self.cancel_btn.setStyleSheet("padding: 10px 20px;")
        
        button_layout.addStretch()
        button_layout.addWidget(self.cancel_btn)
        button_layout.addWidget(self.export_btn)
        
        layout.addLayout(button_layout)
        
    def get_settings(self):
        """Get export settings"""
        return {
            'quality': self.quality_spin.value(),
            'open_folder': self.open_folder_check.isChecked(),
            'format': 'webp' if self.webp_radio.isChecked() else 'jpeg'
        }
