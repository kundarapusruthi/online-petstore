#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from store.models import Product, Category

def create_contextual_product_image(product):
    """Create image based on product's specific data and context"""
    
    # Analyze product data for context
    product_name = product.name.lower()
    product_type = product.product_type
    category_name = product.category.name if product.category else 'General'
    price_range = get_price_range(product.price)
    is_featured = product.is_featured
    stock_level = get_stock_level(product.stock_quantity)
    
    # Generate image based on product context
    if product_type == 'food':
        return create_contextual_food_image(product, product_name, category_name, price_range, stock_level)
    elif product_type == 'toys':
        return create_contextual_toy_image(product, product_name, category_name, price_range, stock_level)
    elif product_type == 'accessories':
        return create_contextual_accessory_image(product, product_name, category_name, price_range, stock_level)
    elif product_type == 'medicines':
        return create_contextual_medicine_image(product, product_name, category_name, price_range, stock_level)
    elif product_type == 'grooming':
        return create_contextual_grooming_image(product, product_name, category_name, price_range, stock_level)
    else:
        return create_contextual_generic_image(product, product_name, category_name, price_range, stock_level)

def get_price_range(price):
    """Determine price range category"""
    if price < 20:
        return 'budget'
    elif price < 50:
        return 'mid_range'
    elif price < 100:
        return 'premium'
    else:
        return 'luxury'

def get_stock_level(stock):
    """Determine stock level category"""
    if stock == 0:
        return 'out_of_stock'
    elif stock < 10:
        return 'low_stock'
    elif stock < 50:
        return 'medium_stock'
    else:
        return 'high_stock'

def create_contextual_food_image(product, product_name, category_name, price_range, stock_level):
    """Create contextual food image based on product data"""
    
    # Color schemes based on context
    colors = {
        'dog': {
            'budget': (139, 69, 19),      # Brown
            'mid_range': (255, 140, 0),   # Dark orange
            'premium': (255, 215, 0),     # Gold
            'luxury': (218, 165, 32)      # Goldenrod
        },
        'cat': {
            'budget': (128, 128, 128),    # Gray
            'mid_range': (255, 140, 0),   # Dark orange
            'premium': (255, 105, 180),   # Hot pink
            'luxury': (147, 112, 219)     # Medium purple
        },
        'bird': {
            'budget': (0, 128, 0),        # Green
            'mid_range': (50, 205, 50),   # Lime green
            'premium': (255, 215, 0),     # Gold
            'luxury': (255, 255, 0)       # Yellow
        },
        'fish': {
            'budget': (0, 0, 139),        # Dark blue
            'mid_range': (30, 144, 255),  # Dodger blue
            'premium': (0, 191, 255),    # Deep sky blue
            'luxury': (135, 206, 235)    # Sky blue
        }
    }
    
    # Determine animal type from product name
    animal_type = 'dog'  # default
    if 'cat' in product_name:
        animal_type = 'cat'
    elif 'bird' in product_name:
        animal_type = 'bird'
    elif 'fish' in product_name:
        animal_type = 'fish'
    
    primary_color = colors.get(animal_type, {}).get(price_range, (139, 69, 19))
    
    # Create image
    img = Image.new('RGB', (350, 350), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Background based on price range
    if price_range == 'budget':
        bg_color = (248, 248, 248)  # Light gray
    elif price_range == 'mid_range':
        bg_color = (255, 250, 240)  # Cornsilk
    elif price_range == 'premium':
        bg_color = (255, 248, 220)  # Lemon chiffon
    else:  # luxury
        bg_color = (255, 250, 205)  # Lemon meringue
    
    # Draw gradient background
    for i in range(350):
        alpha = i / 350
        color = tuple(int(bg_color[j] + (255 - bg_color[j]) * alpha * 0.3) for j in range(3))
        draw.line([(0, i), (350, i)], fill=color)
    
    # Draw food container based on price range
    if price_range == 'budget':
        # Simple bowl
        draw.ellipse([100, 120, 250, 200], fill=primary_color)
    elif price_range == 'mid_range':
        # Standard bowl with design
        draw.ellipse([100, 120, 250, 200], fill=primary_color)
        draw.ellipse([100, 120, 250, 200], fill=(255, 255, 255, 50))
    elif price_range == 'premium':
        # Premium bowl with details
        draw.ellipse([90, 110, 260, 210], fill=primary_color)
        draw.ellipse([90, 110, 260, 210], fill=(255, 255, 255, 40))
        draw.ellipse([90, 110, 260, 210], outline=(255, 215, 0), width=2)
    else:  # luxury
        # Luxury bowl with gold trim
        draw.ellipse([85, 105, 265, 215], fill=primary_color)
        draw.ellipse([85, 105, 265, 215], fill=(255, 255, 255, 30))
        draw.ellipse([85, 105, 265, 215], outline=(255, 215, 0), width=3)
    
    # Draw food items based on stock level
    food_count = min(20, max(5, product.stock_quantity // 5))
    for i in range(food_count):
        x = random.randint(110, 240)
        y = random.randint(130, 190)
        size = random.randint(3, 8)
        
        if stock_level == 'low_stock':
            food_color = (255, 200, 200)  # Light red
        elif stock_level == 'out_of_stock':
            food_color = (200, 200, 200)  # Gray
        else:
            food_color = (255, 255, 255)  # White
        
        draw.ellipse([x, y, x + size, y + size], fill=food_color)
    
    # Add animal-specific icon
    if animal_type == 'dog':
        # Draw bone
        draw.polygon([140, 80, 180, 80, 180, 95, 200, 95, 200, 80, 240, 80, 240, 95, 200, 95, 200, 110, 180, 110, 180, 95, 140, 95, 140, 80], fill=primary_color)
    elif animal_type == 'cat':
        # Draw fish
        draw.ellipse([150, 70, 200, 100], fill=primary_color)
        draw.polygon([200, 85, 215, 80, 215, 90], fill=primary_color)
    elif animal_type == 'bird':
        # Draw bird silhouette
        draw.ellipse([160, 70, 190, 90], fill=primary_color)
        # Wings
        draw.polygon([160, 80, 140, 70, 145, 85], fill=primary_color)
        draw.polygon([190, 80, 210, 70, 205, 85], fill=primary_color)
    
    # Add price indicator
    add_price_indicator(draw, product.price, price_range)
    
    # Add stock indicator
    add_stock_indicator(draw, stock_level)
    
    # Add product name
    add_product_text(draw, product.name, category_name)
    
    return save_image(img)

def create_contextual_toy_image(product, product_name, category_name, price_range, stock_level):
    """Create contextual toy image based on product data"""
    
    # Color schemes for toys
    colors = {
        'budget': (128, 128, 128),      # Gray
        'mid_range': (255, 69, 0),     # Red-orange
        'premium': (255, 20, 147),      # Deep pink
        'luxury': (138, 43, 226)        # Blue violet
    }
    
    primary_color = colors.get(price_range, (128, 128, 128))
    
    # Create image
    img = Image.new('RGB', (350, 350), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Background
    bg_colors = {
        'budget': (240, 240, 240),
        'mid_range': (255, 228, 225),
        'premium': (255, 225, 230),
        'luxury': (230, 230, 250)
    }
    bg_color = bg_colors.get(price_range, (240, 240, 240))
    
    # Draw gradient background
    for i in range(350):
        alpha = i / 350
        color = tuple(int(bg_color[j] + (255 - bg_color[j]) * alpha * 0.3) for j in range(3))
        draw.line([(0, i), (350, i)], fill=color)
    
    # Draw toy based on product name and price range
    if 'ball' in product_name:
        draw_contextual_ball(draw, primary_color, price_range)
    elif 'toy' in product_name and 'feather' in product_name:
        draw_contextual_feather_toy(draw, primary_color, price_range)
    else:
        draw_contextual_generic_toy(draw, primary_color, price_range)
    
    # Add interactivity indicators based on stock
    if stock_level != 'out_of_stock':
        add_interactivity_indicators(draw, stock_level)
    
    # Add price and stock indicators
    add_price_indicator(draw, product.price, price_range)
    add_stock_indicator(draw, stock_level)
    add_product_text(draw, product.name, category_name)
    
    return save_image(img)

def create_contextual_accessory_image(product, product_name, category_name, price_range, stock_level):
    """Create contextual accessory image based on product data"""
    
    colors = {
        'budget': (105, 105, 105),      # Dim gray
        'mid_range': (70, 130, 180),    # Steel blue
        'premium': (128, 0, 128),       # Purple
        'luxury': (0, 0, 139)          # Dark blue
    }
    
    primary_color = colors.get(price_range, (105, 105, 105))
    
    # Create image
    img = Image.new('RGB', (350, 350), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Background
    bg_colors = {
        'budget': (245, 245, 245),
        'mid_range': (240, 248, 255),
        'premium': (248, 240, 252),
        'luxury': (240, 240, 255)
    }
    bg_color = bg_colors.get(price_range, (245, 245, 245))
    
    # Draw gradient background
    for i in range(350):
        alpha = i / 350
        color = tuple(int(bg_color[j] + (255 - bg_color[j]) * alpha * 0.3) for j in range(3))
        draw.line([(0, i), (350, i)], fill=color)
    
    # Draw accessory based on product name
    if 'collar' in product_name or 'bed' in product_name:
        draw_contextual_collar_bed(draw, primary_color, price_range, stock_level)
    else:
        draw_contextual_generic_accessory(draw, primary_color, price_range, stock_level)
    
    # Add quality indicators
    add_quality_indicators(draw, price_range)
    add_price_indicator(draw, product.price, price_range)
    add_stock_indicator(draw, stock_level)
    add_product_text(draw, product.name, category_name)
    
    return save_image(img)

def create_contextual_medicine_image(product, product_name, category_name, price_range, stock_level):
    """Create contextual medicine image based on product data"""
    
    colors = {
        'budget': (34, 139, 34),        # Forest green
        'mid_range': (0, 128, 0),       # Green
        'premium': (0, 100, 0),        # Dark green
        'luxury': (85, 107, 47)        # Olive drab
    }
    
    primary_color = colors.get(price_range, (34, 139, 34))
    
    # Create image
    img = Image.new('RGB', (350, 350), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Medical background
    bg_colors = {
        'budget': (245, 255, 250),
        'mid_range': (240, 255, 240),
        'premium': (230, 255, 230),
        'luxury': (240, 255, 240)
    }
    bg_color = bg_colors.get(price_range, (245, 255, 250))
    
    # Draw gradient background
    for i in range(350):
        alpha = i / 350
        color = tuple(int(bg_color[j] + (255 - bg_color[j]) * alpha * 0.3) for j in range(3))
        draw.line([(0, i), (350, i)], fill=color)
    
    # Draw medicine based on product name
    if 'supplement' in product_name:
        draw_contextual_supplement(draw, primary_color, price_range)
    elif 'shampoo' in product_name:
        draw_contextual_medicine_bottle(draw, primary_color, price_range)
    else:
        draw_contextual_generic_medicine(draw, primary_color, price_range)
    
    # Add medical indicators
    add_medical_indicators(draw, stock_level)
    add_price_indicator(draw, product.price, price_range)
    add_stock_indicator(draw, stock_level)
    add_product_text(draw, product.name, category_name)
    
    return save_image(img)

def create_contextual_grooming_image(product, product_name, category_name, price_range, stock_level):
    """Create contextual grooming image based on product data"""
    
    colors = {
        'budget': (192, 192, 192),      # Silver
        'mid_range': (255, 182, 193),   # Light pink
        'premium': (255, 218, 185),     # Peach
        'luxury': (255, 250, 240)      # Floral white
    }
    
    primary_color = colors.get(price_range, (192, 192, 192))
    
    # Create image
    img = Image.new('RGB', (350, 350), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Grooming background
    bg_colors = {
        'budget': (248, 248, 248),
        'mid_range': (255, 240, 245),
        'premium': (255, 245, 238),
        'luxury': (255, 250, 245)
    }
    bg_color = bg_colors.get(price_range, (248, 248, 248))
    
    # Draw gradient background
    for i in range(350):
        alpha = i / 350
        color = tuple(int(bg_color[j] + (255 - bg_color[j]) * alpha * 0.3) for j in range(3))
        draw.line([(0, i), (350, i)], fill=color)
    
    # Draw grooming product based on name
    if 'shampoo' in product_name:
        draw_contextual_shampoo_bottle(draw, primary_color, price_range)
    else:
        draw_contextual_grooming_brush(draw, primary_color, price_range)
    
    # Add grooming indicators
    add_grooming_indicators(draw, stock_level)
    add_price_indicator(draw, product.price, price_range)
    add_stock_indicator(draw, stock_level)
    add_product_text(draw, product.name, category_name)
    
    return save_image(img)

def create_contextual_generic_image(product, product_name, category_name, price_range, stock_level):
    """Create generic contextual image"""
    
    colors = {
        'budget': (128, 128, 128),
        'mid_range': (100, 149, 237),
        'premium': (255, 140, 0),
        'luxury': (218, 165, 32)
    }
    
    primary_color = colors.get(price_range, (128, 128, 128))
    
    # Create image
    img = Image.new('RGB', (350, 350), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Draw gradient background
    for i in range(350):
        alpha = i / 350
        color = tuple(int(255 + (primary_color[j] - 255) * alpha * 0.3) for j in range(3))
        draw.line([(0, i), (350, i)], fill=color)
    
    # Draw generic product box
    draw.rectangle([100, 100, 250, 200], fill=primary_color)
    draw.rectangle([100, 100, 250, 200], fill=(255, 255, 255, 30))
    
    # Add indicators
    add_price_indicator(draw, product.price, price_range)
    add_stock_indicator(draw, stock_level)
    add_product_text(draw, product.name, category_name)
    
    return save_image(img)

# Helper functions for drawing specific elements
def draw_contextual_ball(draw, color, price_range):
    """Draw contextual ball based on price range"""
    if price_range == 'budget':
        draw.ellipse([125, 100, 225, 200], fill=color)
    elif price_range == 'mid_range':
        draw.ellipse([120, 95, 230, 205], fill=color)
        draw.ellipse([120, 95, 230, 205], fill=(255, 255, 255, 30))
    elif price_range == 'premium':
        draw.ellipse([115, 90, 235, 210], fill=color)
        draw.ellipse([115, 90, 235, 210], fill=(255, 255, 255, 40))
        draw.ellipse([115, 90, 235, 210], outline=(255, 215, 0), width=2)
    else:  # luxury
        draw.ellipse([110, 85, 240, 215], fill=color)
        draw.ellipse([110, 85, 240, 215], fill=(255, 255, 255, 50))
        draw.ellipse([110, 85, 240, 215], outline=(255, 215, 0), width=3)

def draw_contextual_feather_toy(draw, color, price_range):
    """Draw feather toy"""
    # Handle
    handle_color = (139, 69, 19)
    draw.rectangle([170, 120, 180, 180], fill=handle_color)
    
    # Feathers
    for i in range(5):
        x = 160 + i * 6
        draw.line([x, 120, x, 80], fill=color, width=2)
        draw.ellipse([x - 2, 75, x + 2, 85], fill=color)

def draw_contextual_generic_toy(draw, color, price_range):
    """Draw generic toy"""
    draw.rectangle([120, 100, 230, 180], fill=color)
    draw.rectangle([120, 100, 230, 180], fill=(255, 255, 255, 30))

def draw_contextual_collar_bed(draw, color, price_range, stock_level):
    """Draw collar or bed"""
    # Collar
    draw.rectangle([100, 140, 250, 160], fill=color)
    # Buckle
    draw.rectangle([95, 145, 115, 155], fill=(192, 192, 192))
    # Holes
    for i in range(4):
        x = 130 + i * 25
        draw.ellipse([x, 145, x + 6, 155], fill=(255, 255, 255))

def draw_contextual_generic_accessory(draw, color, price_range, stock_level):
    """Draw generic accessory"""
    draw.rectangle([110, 120, 240, 180], fill=color)
    draw.rectangle([110, 120, 240, 180], fill=(255, 255, 255, 30))

def draw_contextual_supplement(draw, color, price_range):
    """Draw supplement container"""
    draw.rectangle([140, 100, 210, 150], fill=color)
    draw.rectangle([135, 95, 215, 100], fill=(255, 0, 0))
    # Pills
    for i in range(3):
        x = 150 + i * 20
        y = 165
        draw.ellipse([x, y, x + 10, y + 6], fill=color)

def draw_contextual_medicine_bottle(draw, color, price_range):
    """Draw medicine bottle"""
    draw.rectangle([150, 80, 200, 140], fill=color)
    draw.rectangle([145, 75, 205, 85], fill=(255, 0, 0))
    # Cross
    draw.line([170, 110, 180, 110], fill=(255, 255, 255), width=2)
    draw.line([175, 105, 175, 115], fill=(255, 255, 255), width=2)

def draw_contextual_generic_medicine(draw, color, price_range):
    """Draw generic medicine"""
    draw.rectangle([130, 90, 220, 140], fill=color)
    draw.rectangle([125, 85, 225, 95], fill=(255, 0, 0))

def draw_contextual_shampoo_bottle(draw, color, price_range):
    """Draw shampoo bottle"""
    draw.rectangle([160, 100, 190, 160], fill=color)
    draw.rectangle([155, 95, 195, 105], fill=color)
    # Cap
    draw.rectangle([160, 90, 190, 100], fill=(255, 0, 0))

def draw_contextual_grooming_brush(draw, color, price_range):
    """Draw grooming brush"""
    handle_color = (139, 69, 19)
    draw.rectangle([175, 140, 185, 180], fill=handle_color)
    # Bristles
    for i in range(8):
        x = 172 + i * 3
        draw.line([x, 140, x, 100], fill=color, width=2)

# Indicator functions
def add_price_indicator(draw, price, price_range):
    """Add price indicator"""
    price_text = f"${price}"
    if price_range == 'budget':
        color = (0, 128, 0)  # Green
    elif price_range == 'mid_range':
        color = (255, 140, 0)  # Orange
    elif price_range == 'premium':
        color = (255, 0, 0)  # Red
    else:  # luxury
        color = (128, 0, 128)  # Purple
    
    try:
        font = ImageFont.truetype("arial.ttf", 14)
    except:
        font = ImageFont.load_default()
    
    draw.text((10, 10), price_text, fill=color, font=font)

def add_stock_indicator(draw, stock_level):
    """Add stock indicator"""
    if stock_level == 'out_of_stock':
        color = (255, 0, 0)  # Red
        text = "OUT OF STOCK"
    elif stock_level == 'low_stock':
        color = (255, 140, 0)  # Orange
        text = "LOW STOCK"
    elif stock_level == 'medium_stock':
        color = (0, 128, 0)  # Green
        text = "IN STOCK"
    else:  # high_stock
        color = (0, 100, 0)  # Dark green
        text = "PLENTY"
    
    try:
        font = ImageFont.truetype("arial.ttf", 12)
    except:
        font = ImageFont.load_default()
    
    draw.text((10, 30), text, fill=color, font=font)

def add_product_text(draw, product_name, category_name):
    """Add product name and category"""
    try:
        title_font = ImageFont.truetype("arial.ttf", 16)
        subtitle_font = ImageFont.truetype("arial.ttf", 12)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
    
    # Product name
    text = product_name[:20]
    text_width = title_font.getlength(text)
    x = (350 - text_width) / 2
    y = 280
    draw.text((x, y), text, fill=(0, 0, 0), font=title_font)
    
    # Category
    cat_text = category_name[:15]
    cat_width = subtitle_font.getlength(cat_text)
    cat_x = (350 - cat_width) / 2
    draw.text((cat_x, y + 20), cat_text, fill=(100, 100, 100), font=subtitle_font)

def add_interactivity_indicators(draw, stock_level):
    """Add interactivity indicators"""
    if stock_level != 'out_of_stock':
        # Add sparkle effects
        positions = [(280, 120), (300, 140), (290, 160)]
        for x, y in positions:
            draw.text((x, y), "✨", fill=(255, 215, 0), font=ImageFont.truetype("arial.ttf", 12))

def add_quality_indicators(draw, price_range):
    """Add quality indicators"""
    if price_range == 'premium':
        draw.text((300, 100), "⭐", fill=(255, 215, 0), font=ImageFont.truetype("arial.ttf", 16))
    elif price_range == 'luxury':
        draw.text((295, 95), "⭐⭐", fill=(255, 215, 0), font=ImageFont.truetype("arial.ttf", 16))

def add_medical_indicators(draw, stock_level):
    """Add medical indicators"""
    draw.text((300, 100), "💊", fill=(0, 128, 0), font=ImageFont.truetype("arial.ttf", 16))

def add_grooming_indicators(draw, stock_level):
    """Add grooming indicators"""
    draw.text((300, 100), "🧼", fill=(0, 0, 139), font=ImageFont.truetype("arial.ttf", 16))

def save_image(img):
    """Save image to BytesIO"""
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG', quality=95)
    img_bytes.seek(0)
    return img_bytes

def create_related_product_images():
    """Create contextual images for all products"""
    print("Creating contextual product images based on product data...")
    
    products = Product.objects.all()
    
    for product in products:
        image_bytes = create_contextual_product_image(product)
        
        # Save image to media directory
        media_dir = 'media/related_product_images'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename with context
        filename = f"{product.name.lower().replace(' ', '_').replace('/', '_')}_{product.product_type}_{product.id}.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update product image field
        product.image = f'related_product_images/{filename}'
        product.save()
        
        print(f"Created contextual image for {product.name} ({product.product_type}, ${product.price}, Stock: {product.stock_quantity})")
    
    print(f"Contextual images created for {products.count()} products!")

if __name__ == '__main__':
    create_related_product_images()
