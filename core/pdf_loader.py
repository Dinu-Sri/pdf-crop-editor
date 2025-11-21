"""
PDF loader with optimized rendering
"""

from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtCore import QSize, Qt
import fitz  # PyMuPDF
from pathlib import Path


class PDFLoader:
    """Handles PDF loading and page rendering"""
    
    def __init__(self):
        self.pdf_document = None
        self.pages = []
        self.pdf_path = None
        
    def load_pdf(self, pdf_path):
        """Load PDF and prepare page data"""
        self.pdf_path = pdf_path
        self.pages = []
        
        try:
            # Open PDF
            self.pdf_document = fitz.open(pdf_path)
            
            # Process each page
            for page_num in range(len(self.pdf_document)):
                page_data = self._load_page(page_num)
                self.pages.append(page_data)
                
            return self.pages
            
        except Exception as e:
            print(f"Error loading PDF: {e}")
            return None
            
    def _load_page(self, page_num):
        """Load a single page with full and thumbnail images"""
        page = self.pdf_document[page_num]
        
        # Get page dimensions
        page_rect = page.rect
        original_size = QSize(int(page_rect.width), int(page_rect.height))
        
        # Render full resolution image (for editing)
        # Use higher DPI for better quality
        zoom = 2.0  # 2x zoom = 144 DPI (good balance)
        mat = fitz.Matrix(zoom, zoom)
        pix = page.get_pixmap(matrix=mat, alpha=False)
        
        # Convert to QImage
        image = QImage(
            pix.samples,
            pix.width,
            pix.height,
            pix.stride,
            QImage.Format.Format_RGB888
        )
        
        # Create a copy to keep the data
        image = image.copy()
        
        # Create thumbnail (for grid view)
        thumbnail = image.scaled(
            200, 280,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        
        return {
            'page_num': page_num,
            'image': image,
            'thumbnail': thumbnail,
            'size': original_size
        }
        
    def get_page(self, page_num):
        """Get page data by index"""
        if 0 <= page_num < len(self.pages):
            return self.pages[page_num]
        return None
        
    def close(self):
        """Close PDF document"""
        if self.pdf_document:
            self.pdf_document.close()
            self.pdf_document = None
            
    def __del__(self):
        """Cleanup"""
        self.close()
