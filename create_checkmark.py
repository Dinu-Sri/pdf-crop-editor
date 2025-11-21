"""
Create checkmark icon for checkbox
"""

from PIL import Image, ImageDraw

# Create checkmark icon (20x20)
def create_checkmark_icon():
    # Create a transparent image
    size = 20
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw checkmark in white
    # Checkmark shape using lines
    draw.line([(4, 10), (8, 14)], fill='white', width=3)
    draw.line([(8, 14), (16, 6)], fill='white', width=3)
    
    img.save('checkmark.png')
    print("Checkmark icon created: checkmark.png")

if __name__ == '__main__':
    create_checkmark_icon()
