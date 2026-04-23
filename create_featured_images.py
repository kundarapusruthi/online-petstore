#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from io import BytesIO
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from store.models import Product

def create_premium_featured_image(product_name, product_type, category_name):
    """Create premium, standout images for featured products"""
    
    # Premium color schemes for featured products
    featured_colors = {
        'food': {
            'dog': (255, 215, 0),      # Gold
            'cat': (255, 105, 180),    # Hot pink
            'bird': (50, 205, 50),     # Lime green
            'fish': (30, 144, 255),    # Dodger blue
        },
        'toys': {
            'dog': (255, 69, 0),       # Red-orange
            'cat': (138, 43, 226),     # Blue violet
            'bird': (255, 140, 0),     # Dark orange
            'fish': (0, 191, 255),     # Deep sky blue
        },
        'accessories': {
            'dog': (0, 0, 139),        # Dark blue
            'cat': (128, 0, 128),      # Purple
            'bird': (255, 215, 0),     # Gold
            'fish': (70, 130, 180),    # Steel blue
        },
        'medicines': {
            'dog': (0, 128, 0),        # Green
            'cat': (0, 100, 0),        # Dark green
            'bird': (85, 107, 47),     # Olive drab
            'fish': (46, 125, 50),     # Olive
        },
        'grooming': {
            'dog': (255, 182, 193),    # Light pink
            'cat': (255, 218, 185),    # Peach
            'bird': (240, 248, 255),   # Alice blue
            'fish': (176, 224, 230),   # Powder blue
        }
    }
    
    # Get premium color
    type_group = product_type
    category_key = category_name.lower() if category_name else 'dog'
    primary_color = featured_colors.get(type_group, {}).get(category_key, (255, 215, 0))
    
    # Create larger, higher quality image for featured products
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Create premium gradient background
    for i in range(400):
        alpha = int(255 * (1 - i / 400))
        fade_color = tuple(int(primary_color[j] + (255 - primary_color[j]) * (i / 400)) for j in range(3))
        draw.line([(0, i), (400, i)], fill=fade_color)
    
    # Add premium border
    draw.rectangle([10, 10, 390, 390], outline=primary_color, width=4)
    draw.rectangle([15, 15, 385, 385], outline=(255, 255, 255), width=2)
    
    # Add featured badge
    draw.ellipse([320, 20, 380, 80], fill=(255, 0, 0))
    draw.text((335, 40), "★", fill=(255, 255, 0), font=ImageFont.truetype("arial.ttf", 24))
    
    # Create premium product design
    if product_type == 'food':
        draw_premium_food_product(draw, product_name, primary_color)
    elif product_type == 'toys':
        draw_premium_toy_product(draw, product_name, primary_color)
    elif product_type == 'accessories':
        draw_premium_accessory_product(draw, product_name, primary_color)
    elif product_type == 'medicines':
        draw_premium_medicine_product(draw, product_name, primary_color)
    elif product_type == 'grooming':
        draw_premium_grooming_product(draw, product_name, primary_color)
    else:
        draw_premium_generic_product(draw, product_name, primary_color)
    
    # Add premium text styling
    try:
        title_font = ImageFont.truetype("arial.ttf", 24)
        subtitle_font = ImageFont.truetype("arial.ttf", 16)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
    
    # Add product name with shadow effect
    text = product_name[:25]
    text_width = title_font.getlength(text)
    x = (400 - text_width) / 2
    y = 320
    
    # Shadow
    draw.text((x + 2, y + 2), text, fill=(200, 200, 200), font=title_font)
    # Main text
    draw.text((x, y), text, fill=(0, 0, 0), font=title_font)
    
    # Add category with premium styling
    category_text = f"★ {category_name[:15]} ★"
    category_width = subtitle_font.getlength(category_text)
    category_x = (400 - category_width) / 2
    draw.text((category_x, y + 30), category_text, fill=primary_color, font=subtitle_font)
    
    # Add "PREMIUM" text
    draw.text((150, 370), "PREMIUM QUALITY", fill=(255, 215, 0), font=subtitle_font)
    
    # Apply slight blur for premium effect
    img = img.filter(ImageFilter.SMOOTH)
    
    # Save to BytesIO
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG', quality=98)
    img_bytes.seek(0)
    
    return img_bytes

def draw_premium_food_product(draw, product_name, color):
    """Draw premium food product"""
    # Draw premium food bowl with shine effect
    draw.ellipse([80, 120, 320, 220], fill=(220, 220, 220), outline=color, width=4)
    draw.ellipse([80, 120, 320, 220], fill=(255, 255, 255, 100))
    
    # Draw premium food with variety
    food_colors = [color, (255, 255, 255), (200, 200, 200)]
    for i in range(20):
        x = random.randint(100, 300)
        y = random.randint(140, 200)
        size = random.randint(4, 10)
        food_color = random.choice(food_colors)
        draw.ellipse([x, y, x + size, y + size], fill=food_color)
    
    # Draw premium bone with shine
    if 'dog' in product_name.lower():
        draw.polygon([140, 80, 180, 80, 180, 100, 220, 100, 220, 80, 260, 80, 260, 100, 220, 100, 220, 120, 180, 120, 180, 100, 140, 100, 140, 80], fill=color)
        draw.polygon([140, 80, 180, 80, 180, 100, 220, 100, 220, 80, 260, 80, 260, 100, 220, 100, 220, 120, 180, 120, 180, 100, 140, 100, 140, 80], fill=(255, 255, 255, 50))
    
    # Draw premium fish for cat food
    elif 'cat' in product_name.lower():
        draw.ellipse([160, 70, 240, 110], fill=color)
        draw.polygon([240, 85, 260, 75, 260, 95], fill=color)
        draw.ellipse([160, 70, 240, 110], fill=(255, 255, 255, 30))

def draw_premium_toy_product(draw, product_name, color):
    """Draw premium toy product"""
    # Draw premium ball with 3D effect
    draw.ellipse([120, 80, 280, 200], fill=color, outline=(0, 0, 0), width=3)
    draw.ellipse([120, 80, 280, 200], fill=(255, 255, 255, 40))
    
    # Draw premium pattern
    pattern_colors = [(255, 255, 255), (200, 200, 200), color]
    for i in range(8):
        x = random.randint(130, 270)
        y = random.randint(90, 190)
        size = random.randint(8, 15)
        pattern_color = random.choice(pattern_colors)
        draw.ellipse([x, y, x + size, y + size], fill=pattern_color)
    
    # Draw premium rope
    draw.line([200, 80, 200, 40], fill=(139, 69, 19), width=5)
    draw.ellipse([180, 30, 220, 50], fill=(255, 0, 0))
    draw.text([190, 35], "★", fill=(255, 255, 0), font=ImageFont.truetype("arial.ttf", 16))

def draw_premium_accessory_product(draw, product_name, color):
    """Draw premium accessory product"""
    # Draw premium collar with metallic effect
    draw.rectangle([100, 120, 300, 150], fill=color)
    draw.rectangle([100, 120, 300, 150], fill=(255, 255, 255, 30))
    
    # Draw premium buckle
    draw.rectangle([95, 130, 115, 140], fill=(192, 192, 192))
    draw.rectangle([95, 130, 115, 140], fill=(255, 255, 255, 50))
    
    # Draw premium holes
    for i in range(4):
        x = 130 + i * 40
        draw.ellipse([x, 130, x + 8, 140], fill=(255, 255, 255))
    
    # Draw premium tag with star
    draw.ellipse([180, 160, 220, 200], fill=(255, 215, 0))
    draw.ellipse([180, 160, 220, 200], fill=(255, 255, 255, 40))
    draw.text([195, 175], "★", fill=(255, 0, 0), font=ImageFont.truetype("arial.ttf", 20))

def draw_premium_medicine_product(draw, product_name, color):
    """Draw premium medicine product"""
    # Draw premium medicine bottle with label
    draw.rectangle([120, 100, 280, 180], fill=color)
    draw.rectangle([120, 100, 280, 180], fill=(255, 255, 255, 30))
    
    # Draw premium cap
    draw.rectangle([115, 90, 285, 105], fill=(255, 0, 0))
    draw.rectangle([115, 90, 285, 105], fill=(255, 255, 255, 50))
    
    # Draw premium cross
    draw.line([195, 130, 205, 130], fill=(255, 255, 255), width=4)
    draw.line([200, 125, 200, 135], fill=(255, 255, 255), width=4)
    
    # Draw premium pills
    pill_colors = [(255, 255, 255), color, (200, 200, 200)]
    for i in range(6):
        x = 140 + i * 20
        y = 145
        pill_color = random.choice(pill_colors)
        draw.ellipse([x, y, x + 18, y + 10], fill=pill_color)
        draw.ellipse([x, y, x + 18, y + 10], fill=(255, 255, 255, 40))

def draw_premium_grooming_product(draw, product_name, color):
    """Draw premium grooming product"""
    # Draw premium brush with metallic handle
    handle_color = (139, 69, 19)
    draw.rectangle([180, 160, 220, 220], fill=handle_color)
    draw.rectangle([180, 160, 220, 220], fill=(255, 255, 255, 40))
    
    # Draw premium bristles with gradient effect
    bristle_colors = [color, (255, 255, 255), (200, 200, 200)]
    for i in range(12):
        x = 175 + i * 4
        y = 160
        bristle_color = random.choice(bristle_colors)
        draw.line([x, y, x, 120], fill=bristle_color, width=3)
    
    # Draw premium soap bubbles with shine
    for i in range(8):
        x = random.randint(100, 150)
        y = random.randint(80, 120)
        size = random.randint(15, 25)
        draw.ellipse([x, y, x + size, y + size], fill=(173, 216, 230), outline=(255, 255, 255), width=2)
        draw.ellipse([x + 2, y + 2, x + 6, y + 6], fill=(255, 255, 255))

def draw_premium_generic_product(draw, product_name, color):
    """Draw premium generic product"""
    # Draw premium gift box with ribbon
    draw.rectangle([100, 120, 300, 200], fill=color)
    draw.rectangle([100, 120, 300, 200], fill=(255, 255, 255, 40))
    
    # Draw premium ribbon
    draw.rectangle([195, 110, 205, 210], fill=(255, 0, 0))
    draw.rectangle([100, 145, 300, 155], fill=(255, 0, 0))
    
    # Draw premium bow
    draw.polygon([200, 110, 180, 130, 180, 90, 220, 90, 220, 130, 200, 110], fill=(255, 0, 0))
    draw.polygon([200, 110, 180, 130, 180, 90, 220, 90, 220, 130, 200, 110], fill=(255, 255, 255, 50))
    
    # Add sparkles
    sparkle_positions = [(120, 100), (280, 100), (150, 220), (250, 220)]
    for x, y in sparkle_positions:
        draw.text([x, y], "✨", fill=(255, 215, 0), font=ImageFont.truetype("arial.ttf", 12))

def create_featured_product_images():
    """Create premium images for featured products"""
    print("Creating premium images for featured products...")
    
    # Get all featured products
    featured_products = Product.objects.filter(is_featured=True)
    
    if not featured_products:
        print("No featured products found. Marking some products as featured...")
        # Mark some products as featured if none exist
        all_products = Product.objects.all()[:3]
        for product in all_products:
            product.is_featured = True
            product.save()
        featured_products = all_products
    
    for product in featured_products:
        image_bytes = create_premium_featured_image(
            product.name, 
            product.product_type, 
            product.category.name if product.category else 'General'
        )
        
        # Save image to media directory
        media_dir = 'media/featured_products'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename with featured prefix
        filename = f"featured_{product.name.lower().replace(' ', '_').replace('/', '_')}_{product.id}.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update product image field
        product.image = f'featured_products/{filename}'
        product.save()
        
        print(f"Created premium featured image for {product.name} ({product.product_type})")
    
    print(f"Premium images created for {featured_products.count()} featured products!")

if __name__ == '__main__':
    create_featured_product_images()
