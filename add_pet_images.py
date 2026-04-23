#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from users.models import Pet

def create_sample_pet_image(pet_name, pet_species, pet_age):
    """Create a simple pet image with pet information"""
    # Define colors for different species
    species_colors = {
        'dog': (139, 69, 19),      # Brown
        'cat': (255, 140, 0),      # Dark orange
        'bird': (0, 128, 0),       # Green
        'rabbit': (128, 128, 128), # Gray
        'fish': (0, 191, 255),     # Deep sky blue
        'hamster': (255, 215, 0),  # Gold
    }
    
    color = species_colors.get(pet_species.lower(), (128, 128, 128))
    
    # Create image with pet information
    img = Image.new('RGB', (200, 200), color)
    draw = ImageDraw.Draw(img)
    
    # Add pet icon based on species
    try:
        font = ImageFont.truetype("arial.ttf", 40)
    except:
        font = ImageFont.load_default()
    
    # Simple pet icons
    if pet_species.lower() == 'dog':
        # Draw simple dog face
        draw.ellipse([50, 60, 150, 140], fill=(255, 255, 255))  # Face
        draw.ellipse([70, 80, 90, 100], fill=(0, 0, 0))  # Left eye
        draw.ellipse([110, 80, 130, 100], fill=(0, 0, 0))  # Right eye
        draw.ellipse([90, 110, 110, 130], fill=(0, 0, 0))  # Nose
        draw.arc([70, 120, 130, 140], 0, 180, fill=(0, 0, 0))  # Mouth
    elif pet_species.lower() == 'cat':
        # Draw simple cat face
        draw.ellipse([50, 60, 150, 140], fill=(255, 255, 255))  # Face
        draw.polygon([70, 90, 80, 80, 90, 90], fill=(0, 0, 0))  # Left ear
        draw.polygon([110, 90, 120, 80, 130, 90], fill=(0, 0, 0))  # Right ear
        draw.ellipse([75, 85, 85, 95], fill=(0, 0, 0))  # Left eye
        draw.ellipse([115, 85, 125, 95], fill=(0, 0, 0))  # Right eye
        draw.polygon([90, 110, 100, 120, 110, 110], fill=(255, 192, 203))  # Nose
    else:
        # Generic pet face
        draw.ellipse([50, 60, 150, 140], fill=(255, 255, 255))  # Face
        draw.ellipse([70, 80, 90, 100], fill=(0, 0, 0))  # Left eye
        draw.ellipse([110, 80, 130, 100], fill=(0, 0, 0))  # Right eye
        draw.ellipse([90, 110, 110, 130], fill=(0, 0, 0))  # Nose
    
    # Add pet name
    try:
        name_font = ImageFont.truetype("arial.ttf", 16)
    except:
        name_font = ImageFont.load_default()
    
    text = pet_name[:10]  # Limit name length
    text_width = name_font.getlength(text)
    x = (200 - text_width) / 2
    y = 160
    draw.text((x, y), text, fill="white", font=name_font)
    
    # Save to BytesIO
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG')
    img_bytes.seek(0)
    
    return img_bytes

def add_pet_images():
    """Add sample images to all pets"""
    print("Adding sample pet images...")
    
    pets = Pet.objects.all()
    
    for pet in pets:
        image_bytes = create_sample_pet_image(pet.name, pet.species, pet.age)
        
        # Save image to media directory
        media_dir = 'media/pet_images'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename
        filename = f"{pet.name.lower().replace(' ', '_')}_{pet.id}.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update pet image field
        pet.image = f'pet_images/{filename}'
        pet.save()
        
        print(f"Added image for {pet.name} ({pet.species})")
    
    print("Pet images added successfully!")

if __name__ == '__main__':
    add_pet_images()
