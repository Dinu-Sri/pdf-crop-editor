"""
Image exporter for WebP format
"""

from PyQt6.QtGui import QImage
from PyQt6.QtCore import QRect, QBuffer, QIODevice
from pathlib import Path
from PIL import Image
import io


class ImageExporter:
    """Handles image export to WebP format"""
    
    def __init__(self):
        pass
        
    def export_page(self, qimage: QImage, output_path: Path, crop_rect: QRect = None, quality: int = 85, format: str = 'webp'):
        """
        Export a page as WebP or JPEG image
        
        Args:
            qimage: QImage to export
            output_path: Output file path
            crop_rect: Optional crop rectangle
            quality: Image quality (1-100)
            format: 'webp' or 'jpeg'
        """
        try:
            # Apply crop if specified
            if crop_rect:
                qimage = qimage.copy(crop_rect)
            
            # Convert QImage to PIL Image
            # Save QImage to buffer using QBuffer
            buffer = QBuffer()
            buffer.open(QIODevice.OpenModeFlag.WriteOnly)
            qimage.save(buffer, "PNG")
            buffer.close()
            
            # Get bytes and open with PIL
            png_bytes = buffer.data().data()
            pil_image = Image.open(io.BytesIO(png_bytes))
            
            # Convert to RGB if needed (WebP doesn't support RGBA well)
            if pil_image.mode in ('RGBA', 'LA', 'P'):
                # Create white background
                background = Image.new('RGB', pil_image.size, (255, 255, 255))
                if pil_image.mode == 'P':
                    pil_image = pil_image.convert('RGBA')
                if pil_image.mode in ('RGBA', 'LA'):
                    background.paste(pil_image, mask=pil_image.split()[-1])
                else:
                    background.paste(pil_image)
                pil_image = background
            elif pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
            
            # Save as WebP or JPEG
            if format.lower() == 'jpeg':
                pil_image.save(
                    output_path,
                    'JPEG',
                    quality=quality,
                    optimize=True
                )
            else:
                pil_image.save(
                    output_path,
                    'WEBP',
                    quality=quality,
                    method=6  # Best compression (slower but smaller files)
                )
            
            return True
            
        except Exception as e:
            print(f"Error exporting image: {e}")
            return False
            
    def batch_export(self, pages, output_dir: Path, crop_data: dict, quality: int = 85, 
                     filename_pattern: str = "{name}_{num:02d}.webp"):
        """
        Batch export multiple pages
        
        Args:
            pages: List of page data dictionaries
            output_dir: Output directory
            crop_data: Dictionary of crop rectangles by page index
            quality: WebP quality
            filename_pattern: Filename pattern with {name} and {num} placeholders
        """
        results = []
        
        for i, page_data in enumerate(pages):
            crop_rect = crop_data.get(i)
            
            # Generate filename
            filename = filename_pattern.format(name="page", num=i+1)
            output_path = output_dir / filename
            
            # Export
            success = self.export_page(
                page_data['image'],
                output_path,
                crop_rect,
                quality
            )
            
            results.append({
                'page': i,
                'success': success,
                'path': output_path
            })
            
        return results
