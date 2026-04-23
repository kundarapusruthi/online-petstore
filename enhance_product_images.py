#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from store.models import Product

def create_enhanced_product_image(product_name, product_type, category_name):
    """Create enhanced product images with better design"""
    
    # Define colors for different product types
    type_colors = {
        'food': {
            'dog': (139, 69, 19),      # Brown
            'cat': (255, 140, 0),      # Dark orange
            'bird': (0, 128, 0),       # Green
            'fish': (0, 191, 255),     # Deep sky blue
        },
        'toys': {
            'dog': (255, 20, 147),     # Deep pink
            'cat': (255, 105, 180),    # Hot pink
            'bird': (255, 215, 0),     # Gold
            'fish': (64, 224, 208),    # Turquoise
        },
        'accessories': {
            'dog': (70, 130, 180),     # Steel blue
            'cat': (147, 112, 219),    # Medium purple
            'bird': (255, 165, 0),     # Orange
            'fish': (72, 61, 139),     # Dark slate blue
        },
        'medicines': {
            'dog': (34, 139, 34),      # Forest green
            'cat': (60, 179, 113),     # Medium sea green
            'bird': (46, 125, 50),     # Olive
            'fish': (0, 100, 0),       # Dark green
        },
        'grooming': {
            'dog': (255, 182, 193),    # Light pink
            'cat': (255, 218, 185),    # Peach
            'bird': (240, 248, 255),   # Alice blue
            'fish': (176, 224, 230),   # Powder blue
        }
    }
    
    # Get color based on product type and category
    type_group = product_type
    category_key = category_name.lower() if category_name else 'dog'
    color = type_colors.get(type_group, {}).get(category_key, (128, 128, 128))
    
    # Create image with better design
    img = Image.new('RGB', (300, 300), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Add gradient background
    for i in range(300):
        alpha = int(255 * (1 - i / 300))
        draw.line([(0, i), (300, i)], fill=color + (alpha,))
    
    # Add product-specific design
    if product_type == 'food':
        draw_food_product(draw, product_name, color)
    elif product_type == 'toys':
        draw_toy_product(draw, product_name, color)
    elif product_type == 'accessories':
        draw_accessory_product(draw, product_name, color)
    elif product_type == 'medicines':
        draw_medicine_product(draw, product_name, color)
    elif product_type == 'grooming':
        draw_grooming_product(draw, product_name, color)
    else:
        draw_generic_product(draw, product_name, color)
    
    # Add product name
    try:
        font = ImageFont.truetype("arial.ttf", 20)
        small_font = ImageFont.truetype("arial.ttf", 14)
    except:
        font = ImageFont.load_default()
        small_font = ImageFont.load_default()
    
    # Add product name at bottom
    text = product_name[:20]  # Limit name length
    text_width = font.getlength(text)
    x = (300 - text_width) / 2
    y = 260
    
    # Add text background
    draw.rectangle([x - 5, y - 5, x + text_width + 5, y + 25], fill=(255, 255, 255, 200))
    draw.text((x, y), text, fill=(0, 0, 0), font=font)
    
    # Add category label
    category_text = category_name[:15]
    category_width = small_font.getlength(category_text)
    category_x = (300 - category_width) / 2
    draw.text((category_x, y + 25), category_text, fill=(100, 100, 100), font=small_font)
    
    # Save to BytesIO
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG', quality=95)
    img_bytes.seek(0)
    
    return img_bytes

def draw_food_product(draw, product_name, color):
    """Draw food-related product"""
    # Draw food bowl
    draw.ellipse([50, 80, 250, 180], fill=(200, 200, 200), outline=color, width=3)
    # Draw food inside
    for i in range(15):
        x = random.randint(70, 230)
        y = random.randint(100, 160)
        size = random.randint(3, 8)
        draw.ellipse([x, y, x + size, y + size], fill=color)
    
    # Draw bone icon for dog food
    if 'dog' in product_name.lower():
        draw.polygon([120, 40, 140, 40, 140, 50, 160, 50, 160, 40, 180, 40, 180, 50, 160, 50, 160, 60, 140, 60, 140, 50, 120, 50, 120, 40], fill=color)
    # Draw fish icon for cat food
    elif 'cat' in product_name.lower():
        draw.ellipse([130, 40, 170, 70], fill=color)
        draw.polygon([170, 50, 180, 45, 180, 55], fill=color)

def draw_toy_product(draw, product_name, color):
    """Draw toy-related product"""
    # Draw ball
    draw.ellipse([100, 60, 200, 160], fill=color, outline=(0, 0, 0), width=2)
    # Draw pattern
    for i in range(5):
        x = random.randint(110, 190)
        y = random.randint(70, 150)
        draw.ellipse([x, y, x + 10, y + 10], fill=(255, 255, 255))
    
    # Draw string
    draw.line([150, 60, 150, 30], fill=(139, 69, 19), width=3)
    draw.ellipse([140, 25, 160, 35], fill=(255, 0, 0))

def draw_accessory_product(draw, product_name, color):
    """Draw accessory-related product"""
    # Draw collar
    draw.rectangle([80, 90, 220, 110], fill=color)
    # Draw buckle
    draw.rectangle([85, 95, 95, 105], fill=(192, 192, 192))
    # Draw holes
    for i in range(3):
        x = 110 + i * 30
        draw.ellipse([x, 95, x + 5, 105], fill=(255, 255, 255))
    
    # Draw tag
    draw.ellipse([140, 120, 160, 140], fill=(255, 215, 0))
    draw.text((145, 125), 'P', fill=(0, 0, 0), font=ImageFont.load_default())

def draw_medicine_product(draw, product_name, color):
    """Draw medicine-related product"""
    # Draw pill bottle
    draw.rectangle([100, 80, 200, 160], fill=color, outline=(0, 0, 0), width=2)
    # Draw cap
    draw.rectangle([95, 70, 205, 85], fill=(255, 0, 0))
    # Draw cross
    draw.line([145, 100, 155, 100], fill=(255, 255, 255), width=3)
    draw.line([150, 95, 150, 105], fill=(255, 255, 255), width=3)
    
    # Draw pills
    for i in range(3):
        x = 120 + i * 20
        y = 120
        draw.ellipse([x, y, x + 15, y + 8], fill=(255, 255, 255))

def draw_grooming_product(draw, product_name, color):
    """Draw grooming-related product"""
    # Draw brush
    handle_color = (139, 69, 19)
    draw.rectangle([140, 140, 160, 180], fill=handle_color)
    # Draw bristles
    for i in range(8):
        x = 135 + i * 4
        draw.line([x, 140, x, 120], fill=color, width=2)
    
    # Draw soap bubbles
    for i in range(5):
        x = random.randint(80, 120)
        y = random.randint(60, 100)
        size = random.randint(10, 20)
        draw.ellipse([x, y, x + size, y + size], fill=(173, 216, 230), outline=(255, 255, 255))

def draw_generic_product(draw, product_name, color):
    """Draw generic product"""
    # Draw box
    draw.rectangle([80, 80, 220, 160], fill=color, outline=(0, 0, 0), width=2)
    # Draw ribbon
    draw.rectangle([145, 70, 155, 170], fill=(255, 0, 0))
    draw.rectangle([80, 95, 220, 105], fill=(255, 0, 0))
    # Draw bow
    draw.polygon([150, 70, 140, 80, 140, 60, 160, 60, 160, 80, 150, 70], fill=(255, 0, 0))

def enhance_product_images():
    """Enhance all product images"""
    print("Enhancing product images...")
    
    products = Product.objects.all()
    
    for product in products:
        image_bytes = create_enhanced_product_image(
            product.name, 
            product.product_type, 
            product.category.name if product.category else 'General'
        )
        
        # Save image to media directory
        media_dir = 'media/product_images'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename
        filename = f"{product.name.lower().replace(' ', '_').replace('/', '_')}_{product.id}.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update product image field
        product.image = f'product_images/{filename}'
        product.save()
        
        print(f"Enhanced image for {product.name} ({product.product_type})")
    
    print("Product images enhanced successfully!")

if __name__ == '__main__':
    enhance_product_images()
