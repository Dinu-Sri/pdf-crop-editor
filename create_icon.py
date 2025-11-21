"""
Simple icon generator for PDF Crop Editor
Creates a basic icon using Pillow
"""

from PIL import Image, ImageDraw, ImageFont

def create_app_icon():
    """Create a simple application icon"""
    # Create icon in multiple sizes
    sizes = [16, 32, 48, 64, 128, 256]
    
    for size in sizes:
        # Create image with transparent background
        img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw background circle
        margin = size // 8
        draw.ellipse([margin, margin, size-margin, size-margin], 
                     fill='#007acc', outline='#005a9e', width=max(1, size//32))
        
        # Draw scissors symbol (simplified)
        center_y = size // 2
        line_width = max(2, size // 16)
        
        # Scissors handles (circles)
        handle_size = size // 6
        left_x = size // 3
        right_x = 2 * size // 3
        
        draw.ellipse([left_x - handle_size//2, center_y - handle_size//2,
                      left_x + handle_size//2, center_y + handle_size//2],
                     fill='white')
        draw.ellipse([right_x - handle_size//2, center_y - handle_size//2,
                      right_x + handle_size//2, center_y + handle_size//2],
                     fill='white')
        
        # Scissors blades (lines)
        draw.line([left_x, center_y, size//2, size//4], fill='white', width=line_width)
        draw.line([right_x, center_y, size//2, size//4], fill='white', width=line_width)
        draw.line([left_x, center_y, size//2, 3*size//4], fill='white', width=line_width)
        draw.line([right_x, center_y, size//2, 3*size//4], fill='white', width=line_width)
        
        # Save icon
        img.save(f'icon_{size}.png')
    
    # Create .ico file with multiple sizes
    icons = [Image.open(f'icon_{size}.png') for size in [16, 32, 48, 64, 128, 256]]
    icons[0].save('app_icon.ico', format='ICO', sizes=[(s, s) for s in sizes])
    
    print("✓ Icon created: app_icon.ico")
    print("✓ PNG icons created: icon_16.png to icon_256.png")

if __name__ == "__main__":
    create_app_icon()
