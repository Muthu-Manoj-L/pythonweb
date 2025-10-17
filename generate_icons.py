"""
Generate PWA icon files from SVG
Run: python generate_icons.py
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    # Get the directory where this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    icons_dir = os.path.join(script_dir, 'core', 'static', 'core', 'icons')
    
    def create_icon(size):
        """Create a gradient icon with DS text"""
        # Create image with gradient background
        img = Image.new('RGB', (size, size), color='#667eea')
        draw = ImageDraw.Draw(img)
        
        # Draw gradient (simplified - top to bottom)
        for y in range(size):
            r = int(102 + (118 - 102) * (y / size))
            g = int(126 + (75 - 126) * (y / size))
            b = int(234 + (162 - 234) * (y / size))
            draw.line([(0, y), (size, y)], fill=(r, g, b))
        
        # Draw circle
        center = size // 2
        radius = int(size * 0.3)
        draw.ellipse(
            [center - radius, center - radius, center + radius, center + radius],
            fill='white',
            outline='white',
            width=int(size * 0.02)
        )
        
        # Draw DS text
        try:
            font_size = int(size * 0.25)
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            font = ImageFont.load_default()
        
        text = "DS"
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        text_x = (size - text_width) // 2
        text_y = (size - text_height) // 2 - int(size * 0.02)
        
        draw.text((text_x, text_y), text, fill='#667eea', font=font)
        
        return img
    
    # Create icons
    print("Generating PWA icons...")
    
    # 192x192 icon
    icon_192 = create_icon(192)
    icon_192_path = os.path.join(icons_dir, 'icon-192.png')
    icon_192.save(icon_192_path, 'PNG')
    print(f"✅ Created {icon_192_path}")
    
    # 512x512 icon
    icon_512 = create_icon(512)
    icon_512_path = os.path.join(icons_dir, 'icon-512.png')
    icon_512.save(icon_512_path, 'PNG')
    print(f"✅ Created {icon_512_path}")
    
    print("\n✨ Icons generated successfully!")
    print("You can now install the PWA on your mobile device.")

except ImportError:
    print("⚠️  Pillow (PIL) not installed.")
    print("\nTo generate PNG icons, install Pillow:")
    print("  pip install Pillow")
    print("\nThen run:")
    print("  python generate_icons.py")
    print("\n📝 Note: The app will work without PNG icons, but they improve the PWA experience.")
    print("You can also create icons manually using any image editor and save them as:")
    print("  - core/static/core/icons/icon-192.png (192x192 pixels)")
    print("  - core/static/core/icons/icon-512.png (512x512 pixels)")
