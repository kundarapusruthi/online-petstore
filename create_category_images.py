#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from store.models import Category

def create_category_image(category_name):
    """Create unique image for each shop category"""
    
    # Define unique colors and themes for each category
    category_themes = {
        'Food': {
            'primary_color': (255, 140, 0),      # Dark orange
            'secondary_color': (255, 215, 0),    # Gold
            'background': (255, 248, 220),       # Cornsilk
            'icon': '🍖',
            'description': 'Nutritious food for pets'
        },
        'Toys': {
            'primary_color': (255, 20, 147),      # Deep pink
            'secondary_color': (138, 43, 226),    # Blue violet
            'background': (255, 228, 225),       # Misty rose
            'icon': '🎾',
            'description': 'Fun toys for playtime'
        },
        'Accessories': {
            'primary_color': (70, 130, 180),      # Steel blue
            'secondary_color': (100, 149, 237),   # Cornflower blue
            'background': (240, 248, 255),       # Alice blue
            'icon': '🦴',
            'description': 'Essential pet accessories'
        },
        'Medicines': {
            'primary_color': (34, 139, 34),       # Forest green
            'secondary_color': (60, 179, 113),    # Medium sea green
            'background': (245, 255, 250),       # Mint cream
            'icon': '💊',
            'description': 'Health and wellness products'
        },
        'Grooming': {
            'primary_color': (255, 182, 193),     # Light pink
            'secondary_color': (255, 218, 185),   # Peach
            'background': (255, 250, 240),       # Floral white
            'icon': '🧼',
            'description': 'Grooming and hygiene products'
        }
    }
    
    # Get theme for category
    theme = category_themes.get(category_name, {
        'primary_color': (128, 128, 128),
        'secondary_color': (169, 169, 169),
        'background': (248, 248, 248),
        'icon': '📦',
        'description': 'Pet products'
    })
    
    # Create image
    img = Image.new('RGB', (400, 300), theme['background'])
    draw = ImageDraw.Draw(img)
    
    # Create gradient background
    for i in range(300):
        alpha = i / 300
        color = tuple(int(theme['background'][j] + (theme['primary_color'][j] - theme['background'][j]) * alpha) for j in range(3))
        draw.line([(0, i), (400, i)], fill=color)
    
    # Draw category-specific design
    if category_name == 'Food':
        draw_food_category_design(draw, theme)
    elif category_name == 'Toys':
        draw_toys_category_design(draw, theme)
    elif category_name == 'Accessories':
        draw_accessories_category_design(draw, theme)
    elif category_name == 'Medicines':
        draw_medicines_category_design(draw, theme)
    elif category_name == 'Grooming':
        draw_grooming_category_design(draw, theme)
    else:
        draw_generic_category_design(draw, theme)
    
    # Add category name
    try:
        title_font = ImageFont.truetype("arial.ttf", 32)
        subtitle_font = ImageFont.truetype("arial.ttf", 16)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
    
    # Draw category name with shadow
    text = category_name.upper()
    text_width = title_font.getlength(text)
    x = (400 - text_width) / 2
    y = 200
    
    # Shadow
    draw.text((x + 2, y + 2), text, fill=(200, 200, 200), font=title_font)
    # Main text
    draw.text((x, y), text, fill=theme['primary_color'], font=title_font)
    
    # Add description
    desc = theme['description']
    desc_width = subtitle_font.getlength(desc)
    desc_x = (400 - desc_width) / 2
    draw.text((desc_x, y + 40), desc, fill=theme['secondary_color'], font=subtitle_font)
    
    # Add decorative elements
    draw_category_decorations(draw, theme)
    
    # Save to BytesIO
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG', quality=95)
    img_bytes.seek(0)
    
    return img_bytes

def draw_food_category_design(draw, theme):
    """Draw food category specific design"""
    # Draw food bowls
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Large central bowl
    draw.ellipse([150, 80, 250, 140], fill=primary_color, outline=secondary_color, width=3)
    
    # Food items in bowl
    import random
    for i in range(8):
        x = random.randint(160, 240)
        y = random.randint(90, 130)
        size = random.randint(4, 8)
        draw.ellipse([x, y, x + size, y + size], fill=secondary_color)
    
    # Small bowls on sides
    draw.ellipse([80, 100, 120, 130], fill=secondary_color)
    draw.ellipse([280, 100, 320, 130], fill=secondary_color)

def draw_toys_category_design(draw, theme):
    """Draw toys category specific design"""
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Draw various toys
    # Ball
    draw.ellipse([160, 70, 240, 130], fill=primary_color, outline=secondary_color, width=2)
    # Pattern on ball
    for i in range(5):
        import random
        x = random.randint(170, 230)
        y = random.randint(80, 120)
        draw.ellipse([x, y, x + 8, y + 8], fill=secondary_color)
    
    # Bone
    draw.polygon([180, 140, 220, 140, 220, 150, 240, 150, 240, 140, 280, 140, 280, 150, 240, 150, 240, 160, 220, 160, 220, 150, 180, 150, 180, 140], fill=secondary_color)
    
    # Rope toy
    draw.line([200, 60, 200, 40], fill=(139, 69, 19), width=3)
    draw.ellipse([190, 35, 210, 45], fill=primary_color)

def draw_accessories_category_design(draw, theme):
    """Draw accessories category specific design"""
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Draw collar
    draw.rectangle([100, 90, 300, 110], fill=primary_color)
    
    # Buckle
    draw.rectangle([95, 95, 115, 105], fill=secondary_color)
    
    # Holes
    for i in range(5):
        x = 130 + i * 30
        draw.ellipse([x, 95, x + 6, 105], fill=(255, 255, 255))
    
    # Tag
    draw.ellipse([190, 120, 210, 140], fill=secondary_color)
    draw.text([195, 125], "P", fill=(255, 255, 255), font=ImageFont.truetype("arial.ttf", 12))

def draw_medicines_category_design(draw, theme):
    """Draw medicines category specific design"""
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Draw medicine bottles
    # Central bottle
    draw.rectangle([170, 70, 230, 120], fill=primary_color)
    draw.rectangle([165, 65, 235, 75], fill=secondary_color)
    
    # Cross on bottle
    draw.line([195, 90, 205, 90], fill=(255, 255, 255), width=3)
    draw.line([200, 85, 200, 95], fill=(255, 255, 255), width=3)
    
    # Side bottles
    draw.rectangle([120, 80, 150, 110], fill=secondary_color)
    draw.rectangle([250, 80, 280, 110], fill=secondary_color)
    
    # Pills
    for i in range(4):
        x = 130 + i * 35
        y = 130
        draw.ellipse([x, y, x + 12, y + 8], fill=primary_color)

def draw_grooming_category_design(draw, theme):
    """Draw grooming category specific design"""
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Draw brush
    handle_color = (139, 69, 19)
    draw.rectangle([190, 120, 210, 160], fill=handle_color)
    
    # Bristles
    for i in range(10):
        x = 185 + i * 3
        draw.line([x, 120, x, 80], fill=primary_color, width=2)
    
    # Soap bubbles
    import random
    for i in range(6):
        x = random.randint(100, 140)
        y = random.randint(60, 100)
        size = random.randint(10, 20)
        draw.ellipse([x, y, x + size, y + size], fill=(173, 216, 230), outline=secondary_color, width=1)
    
    # Comb
    draw.rectangle([250, 100, 280, 130], fill=secondary_color)
    for i in range(5):
        y = 100 + i * 6
        draw.line([250, y, 255, y], fill=primary_color, width=2)

def draw_generic_category_design(draw, theme):
    """Draw generic category design"""
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Draw gift box
    draw.rectangle([150, 80, 250, 140], fill=primary_color)
    
    # Ribbon
    draw.rectangle([195, 70, 205, 150], fill=secondary_color)
    draw.rectangle([150, 105, 250, 115], fill=secondary_color)
    
    # Bow
    draw.polygon([200, 70, 180, 90, 180, 70, 220, 70, 220, 90, 200, 70], fill=secondary_color)

def draw_category_decorations(draw, theme):
    """Add decorative elements to category images"""
    primary_color, secondary_color = theme['primary_color'], theme['secondary_color']
    
    # Add corner decorations
    corner_size = 20
    
    # Top-left corner
    draw.polygon([0, 0, corner_size, 0, 0, corner_size], fill=primary_color)
    draw.polygon([5, 5, corner_size, 5, 5, corner_size], fill=secondary_color)
    
    # Top-right corner
    draw.polygon([400, 0, 400 - corner_size, 0, 400, corner_size], fill=primary_color)
    draw.polygon([395, 5, 395 - corner_size, 5, 395, corner_size], fill=secondary_color)
    
    # Bottom-left corner
    draw.polygon([0, 300, corner_size, 300, 0, 300 - corner_size], fill=primary_color)
    draw.polygon([5, 295, corner_size, 295, 5, 295 - corner_size], fill=secondary_color)
    
    # Bottom-right corner
    draw.polygon([400, 300, 400 - corner_size, 300, 400, 300 - corner_size], fill=primary_color)
    draw.polygon([395, 295, 395 - corner_size, 295, 395, 295 - corner_size], fill=secondary_color)

def create_category_images():
    """Create images for all shop categories"""
    print("Creating category-specific images for shop...")
    
    categories = Category.objects.all()
    
    if not categories:
        print("No categories found. Creating default categories...")
        # Create default categories
        default_categories = ['Food', 'Toys', 'Accessories', 'Medicines', 'Grooming']
        for cat_name in default_categories:
            category, created = Category.objects.get_or_create(
                name=cat_name,
                defaults={'description': f'Products for {cat_name.lower()}'}
            )
            if created:
                print(f"Created category: {cat_name}")
        categories = Category.objects.all()
    
    for category in categories:
        image_bytes = create_category_image(category.name)
        
        # Save image to media directory
        media_dir = 'media/category_images'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename
        filename = f"{category.name.lower().replace(' ', '_')}_category.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update category image field
        category.image = f'category_images/{filename}'
        category.save()
        
        print(f"Created category image for {category.name}")
    
    print(f"Category images created for {categories.count()} categories!")

if __name__ == '__main__':
    create_category_images()
