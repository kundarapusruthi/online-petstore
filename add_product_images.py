#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from store.models import Product

def create_sample_product_image(product_name, color):
    """Create a simple product image with the product name"""
    # Create image with product name
    img = Image.new('RGB', (300, 300), color)
    draw = ImageDraw.Draw(img)
    
    # Add product name
    try:
        font = ImageFont.truetype("arial.ttf", 20)
    except:
        font = ImageFont.load_default()
    
    # Draw product name centered
    text = product_name
    text_width = font.getlength(text)
    x = (300 - text_width) / 2
    y = 140
    draw.text((x, y), text, fill="white", font=font)
    
    # Add "PetCare" branding
    draw.text((10, 10), "PetCare Store", fill="white", font=font)
    
    # Save to BytesIO
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    
    return img_bytes

def add_product_images():
    """Add sample images to all products"""
    print("Adding sample product images...")
    
    colors = [
        (255, 99, 71),   # Tomato red
        (60, 179, 113),  # Medium sea green
        (106, 90, 205),  # Slate blue
        (255, 165, 0),   # Orange
        (147, 112, 219), # Medium purple
        (255, 20, 147),  # Deep pink
    ]
    
    products = Product.objects.all()
    
    for i, product in enumerate(products):
        color = colors[i % len(colors)]
        image_bytes = create_sample_product_image(product.name, color)
        
        # Save image to media directory
        media_dir = 'media/product_images'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename
        filename = f"{product.name.lower().replace(' ', '_')}.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update product image field
        product.image = f'product_images/{filename}'
        product.save()
        
        print(f"Added image for {product.name}")
    
    print("Product images added successfully!")

if __name__ == '__main__':
    add_product_images()
