#!/usr/bin/env python
import os
import django
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from io import BytesIO
import random
import re

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from store.models import Product, Category

def create_realistic_product_image(product):
    """Create highly realistic image based on comprehensive product analysis"""
    
    # Comprehensive product analysis
    product_analysis = analyze_product_comprehensively(product)
    
    # Generate image based on detailed analysis
    if product.product_type == 'food':
        return create_realistic_food_image(product, product_analysis)
    elif product.product_type == 'toys':
        return create_realistic_toy_image(product, product_analysis)
    elif product.product_type == 'accessories':
        return create_realistic_accessory_image(product, product_analysis)
    elif product.product_type == 'medicines':
        return create_realistic_medicine_image(product, product_analysis)
    elif product.product_type == 'grooming':
        return create_realistic_grooming_image(product, product_analysis)
    else:
        return create_realistic_generic_image(product, product_analysis)

def analyze_product_comprehensively(product):
    """Comprehensive analysis of product for realistic image generation"""
    
    analysis = {
        'name': product.name,
        'description': product.description,
        'price': float(product.price),
        'stock': product.stock_quantity,
        'category': product.category.name if product.category else 'General',
        'product_type': product.product_type,
        'is_featured': product.is_featured,
        'is_available': product.is_available,
        'rating': product.get_average_rating(),
        'created_date': product.created_at,
    }
    
    # Extract specific attributes from name and description
    analysis.update(extract_product_attributes(product.name, product.description))
    
    # Determine quality tier based on multiple factors
    analysis['quality_tier'] = determine_quality_tier(analysis)
    
    # Determine target animal
    analysis['target_animal'] = determine_target_animal(analysis)
    
    # Determine product function
    analysis['product_function'] = determine_product_function(analysis)
    
    # Determine age/size appropriateness
    analysis['target_age'] = determine_target_age(analysis)
    analysis['target_size'] = determine_target_size(analysis)
    
    # Determine brand positioning
    analysis['brand_positioning'] = determine_brand_positioning(analysis)
    
    return analysis

def extract_product_attributes(name, description):
    """Extract specific attributes from product name and description"""
    
    attributes = {
        'ingredients': [],
        'features': [],
        'benefits': [],
        'warnings': [],
        'usage': [],
        'flavors': [],
        'sizes': [],
        'colors': [],
        'materials': [],
        'breed_specific': [],
        'age_specific': [],
    }
    
    # Combine name and description for analysis
    text = f"{name} {description}".lower()
    
    # Extract ingredients
    ingredient_patterns = [
        r'\b(chicken|beef|salmon|turkey|lamb|fish)\b',
        r'\b(rice|oats|barley|wheat|corn|potato)\b',
        r'\b(vitamins|minerals|omega|protein|fiber)\b',
        r'\b(glycerin|glucosamine|chondroitin|probiotics)\b'
    ]
    
    for pattern in ingredient_patterns:
        matches = re.findall(pattern, text)
        attributes['ingredients'].extend(matches)
    
    # Extract features
    feature_patterns = [
        r'\b(organic|natural|grain-free|hypoallergenic|premium)\b',
        r'\b(dental|joint|skin|coat|immune|digestive)\b',
        r'\b(durable|soft|hard|chewy|crunchy)\b',
        r'\b(interactive|educational|training)\b'
    ]
    
    for pattern in feature_patterns:
        matches = re.findall(pattern, text)
        attributes['features'].extend(matches)
    
    # Extract sizes
    size_patterns = [
        r'\b(small|medium|large|x-large|xx-large)\b',
        r'\b(\d+lb|\d+kg|\d+oz|\d+g)\b',
        r'\b(puppy|kitten|adult|senior)\b'
    ]
    
    for pattern in size_patterns:
        matches = re.findall(pattern, text)
        attributes['sizes'].extend(matches)
    
    # Extract materials
    material_patterns = [
        r'\b(rubber|plastic|wood|metal|fabric|leather)\b',
        r'\b(cotton|polyester|nylon|fleece)\b',
        r'\b(stainless|ceramic|bamboo)\b'
    ]
    
    for pattern in material_patterns:
        matches = re.findall(pattern, text)
        attributes['materials'].extend(matches)
    
    # Remove duplicates and return
    for key in attributes:
        attributes[key] = list(set(attributes[key]))
    
    return attributes

def determine_quality_tier(analysis):
    """Determine quality tier based on comprehensive analysis"""
    
    score = 0
    
    # Price factor (40% weight)
    if analysis['price'] >= 100:
        score += 40
    elif analysis['price'] >= 50:
        score += 30
    elif analysis['price'] >= 25:
        score += 20
    else:
        score += 10
    
    # Features factor (25% weight) - with safe access
    premium_features = ['organic', 'natural', 'premium', 'hypoallergenic', 'grain-free']
    features = analysis.get('features', [])
    feature_count = sum(1 for feature in features if feature in premium_features)
    score += min(25, feature_count * 5)
    
    # Rating factor (20% weight) - with safe access
    rating = analysis.get('rating', 0)
    score += min(20, rating * 4)
    
    # Featured status (10% weight) - with safe access
    if analysis.get('is_featured', False):
        score += 10
    
    # Stock availability (5% weight) - with safe access
    if analysis.get('stock', 0) > 0:
        score += 5
    
    if score >= 80:
        return 'luxury'
    elif score >= 60:
        return 'premium'
    elif score >= 40:
        return 'mid_range'
    else:
        return 'budget'

def determine_target_animal(analysis):
    """Determine target animal based on product analysis"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if 'cat' in text or 'kitten' in text or 'feline' in text:
        return 'cat'
    elif 'dog' in text or 'puppy' in text or 'canine' in text:
        return 'dog'
    elif 'bird' in text or 'parrot' in text or 'avian' in text:
        return 'bird'
    elif 'fish' in text or 'aquatic' in text:
        return 'fish'
    else:
        return 'general'

def determine_product_function(analysis):
    """Determine primary product function"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if any(word in text for word in ['health', 'wellness', 'supplement', 'vitamin']):
        return 'health'
    elif any(word in text for word in ['play', 'toy', 'fun', 'interactive']):
        return 'entertainment'
    elif any(word in text for word in ['clean', 'groom', 'wash', 'shampoo']):
        return 'hygiene'
    elif any(word in text for word in ['food', 'treat', 'nutrition', 'diet']):
        return 'nutrition'
    elif any(word in text for word in ['bed', 'house', 'carrier', 'collar']):
        return 'comfort'
    else:
        return 'general'

def determine_target_age(analysis):
    """Determine target age group"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if 'puppy' in text or 'kitten' in text:
        return 'young'
    elif 'senior' in text or 'adult' in text:
        return 'adult'
    else:
        return 'all_ages'

def determine_target_size(analysis):
    """Determine target size"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if 'small' in text or 'toy' in text:
        return 'small'
    elif 'large' in text or 'giant' in text:
        return 'large'
    else:
        return 'all_sizes'

def determine_brand_positioning(analysis):
    """Determine brand positioning"""
    
    if analysis['quality_tier'] == 'luxury':
        return 'premium_brand'
    elif analysis['quality_tier'] == 'premium':
        return 'quality_brand'
    elif analysis['quality_tier'] == 'mid_range':
        return 'mainstream_brand'
    else:
        return 'value_brand'

def create_realistic_food_image(product, analysis):
    """Create realistic food image based on comprehensive analysis"""
    
    # Determine realistic food appearance
    food_type = determine_food_type(analysis)
    animal_type = analysis['target_animal']
    quality_tier = analysis['quality_tier']
    
    # Create image with realistic dimensions
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Realistic background based on quality
    bg_color = get_realistic_background_color(quality_tier, 'food')
    draw_realistic_background(draw, bg_color)
    
    # Draw realistic food container
    draw_realistic_food_container(draw, food_type, animal_type, quality_tier)
    
    # Draw realistic food contents
    draw_realistic_food_contents(draw, food_type, analysis)
    
    # Add realistic serving suggestion
    draw_realistic_serving_suggestion(draw, analysis)
    
    # Add realistic nutritional information
    draw_realistic_nutrition_info(draw, analysis)
    
    # Add realistic branding
    draw_realistic_branding(draw, analysis)
    
    # Add realistic product information
    draw_realistic_product_info(draw, analysis)
    
    return save_realistic_image(img)

def create_realistic_toy_image(product, analysis):
    """Create realistic toy image based on comprehensive analysis"""
    
    toy_type = determine_toy_type(analysis)
    animal_type = analysis['target_animal']
    quality_tier = analysis['quality_tier']
    
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Realistic background
    bg_color = get_realistic_background_color(quality_tier, 'toys')
    draw_realistic_background(draw, bg_color)
    
    # Draw realistic toy
    draw_realistic_toy(draw, toy_type, animal_type, quality_tier, analysis)
    
    # Add realistic play context
    draw_realistic_play_context(draw, analysis)
    
    # Add realistic safety information
    draw_realistic_safety_info(draw, analysis)
    
    # Add realistic product info
    draw_realistic_product_info(draw, analysis)
    
    return save_realistic_image(img)

def create_realistic_accessory_image(product, analysis):
    """Create realistic accessory image based on comprehensive analysis"""
    
    accessory_type = determine_accessory_type(analysis)
    animal_type = analysis['target_animal']
    quality_tier = analysis['quality_tier']
    
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Realistic background
    bg_color = get_realistic_background_color(quality_tier, 'accessories')
    draw_realistic_background(draw, bg_color)
    
    # Draw realistic accessory
    draw_realistic_accessory(draw, accessory_type, animal_type, quality_tier, analysis)
    
    # Add realistic usage context
    draw_realistic_usage_context(draw, analysis)
    
    # Add realistic sizing info
    draw_realistic_sizing_info(draw, analysis)
    
    # Add realistic product info
    draw_realistic_product_info(draw, analysis)
    
    return save_realistic_image(img)

def create_realistic_medicine_image(product, analysis):
    """Create realistic medicine image based on comprehensive analysis"""
    
    medicine_type = determine_medicine_type(analysis)
    quality_tier = analysis['quality_tier']
    
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Medical background
    bg_color = get_realistic_background_color(quality_tier, 'medicines')
    draw_realistic_background(draw, bg_color)
    
    # Draw realistic medicine
    draw_realistic_medicine(draw, medicine_type, quality_tier, analysis)
    
    # Add medical information
    draw_realistic_medical_info(draw, analysis)
    
    # Add dosage information
    draw_realistic_dosage_info(draw, analysis)
    
    # Add realistic product info
    draw_realistic_product_info(draw, analysis)
    
    return save_realistic_image(img)

def create_realistic_grooming_image(product, analysis):
    """Create realistic grooming image based on comprehensive analysis"""
    
    grooming_type = determine_grooming_type(analysis)
    quality_tier = analysis['quality_tier']
    
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Grooming background
    bg_color = get_realistic_background_color(quality_tier, 'grooming')
    draw_realistic_background(draw, bg_color)
    
    # Draw realistic grooming product
    draw_realistic_grooming_product(draw, grooming_type, quality_tier, analysis)
    
    # Add usage instructions
    draw_realistic_usage_instructions(draw, analysis)
    
    # Add realistic product info
    draw_realistic_product_info(draw, analysis)
    
    return save_realistic_image(img)

def create_realistic_generic_image(product, analysis):
    """Create realistic generic image"""
    
    quality_tier = analysis['quality_tier']
    
    img = Image.new('RGB', (400, 400), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Generic background
    bg_color = get_realistic_background_color(quality_tier, 'general')
    draw_realistic_background(draw, bg_color)
    
    # Draw realistic generic product
    draw_realistic_generic_product(draw, quality_tier, analysis)
    
    # Add realistic product info
    draw_realistic_product_info(draw, analysis)
    
    return save_realistic_image(img)

# Realistic drawing functions
def get_realistic_background_color(quality_tier, product_type):
    """Get realistic background color based on quality and product type"""
    
    colors = {
        'luxury': {
            'food': (255, 248, 220),      # Lemon chiffon
            'toys': (248, 248, 255),      # Ghost white
            'accessories': (240, 248, 255), # Alice blue
            'medicines': (245, 255, 250),   # Mint cream
            'grooming': (255, 250, 240),   # Floral white
            'general': (255, 250, 240)
        },
        'premium': {
            'food': (255, 250, 240),      # Floral white
            'toys': (255, 240, 245),      # Lavender blush
            'accessories': (240, 255, 240), # Honeydew
            'medicines': (240, 255, 240),   # Honeydew
            'grooming': (255, 245, 238),   # Seashell
            'general': (250, 250, 250)
        },
        'mid_range': {
            'food': (255, 255, 240),      # Ivory
            'toys': (255, 248, 220),      # Cornsilk
            'accessories': (248, 248, 255), # Ghost white
            'medicines': (245, 245, 245),   # White smoke
            'grooming': (255, 253, 250),   # Snow
            'general': (248, 248, 248)
        },
        'budget': {
            'food': (255, 255, 255),      # White
            'toys': (252, 252, 252),      # gainsboro
            'accessories': (250, 250, 250), # Silver
            'medicines': (248, 248, 248),   # White smoke
            'grooming': (255, 255, 255),   # White
            'general': (255, 255, 255)
        }
    }
    
    return colors.get(quality_tier, {}).get(product_type, (255, 255, 255))

def draw_realistic_background(draw, bg_color):
    """Draw realistic gradient background"""
    
    for i in range(400):
        alpha = i / 400
        color = tuple(int(bg_color[j] + (255 - bg_color[j]) * alpha * 0.2) for j in range(3))
        draw.line([(0, i), (400, i)], fill=color)

def draw_realistic_food_container(draw, food_type, animal_type, quality_tier):
    """Draw realistic food container"""
    
    # Container colors based on quality
    container_colors = {
        'luxury': (139, 69, 19),      # Dark brown
        'premium': (160, 82, 45),     # Sienna
        'mid_range': (205, 133, 63),  # Peru
        'budget': (210, 180, 140)     # Tan
    }
    
    container_color = container_colors.get(quality_tier, (210, 180, 140))
    
    if food_type == 'dry_food':
        # Draw realistic food bag
        draw.rectangle([100, 120, 300, 280], fill=container_color)
        draw.rectangle([100, 120, 300, 280], fill=(255, 255, 255, 20))
        
        # Add bag details
        if quality_tier in ['luxury', 'premium']:
            draw.rectangle([100, 120, 300, 140], fill=(255, 215, 0, 50))
            draw.rectangle([100, 260, 300, 280], fill=(255, 215, 0, 50))
    
    elif food_type == 'wet_food':
        # Draw realistic can
        draw.ellipse([120, 140, 280, 260], fill=container_color)
        draw.ellipse([120, 140, 280, 260], fill=(255, 255, 255, 30))
        
        # Add can details
        if quality_tier in ['luxury', 'premium']:
            draw.ellipse([120, 140, 280, 260], outline=(255, 215, 0), width=2)
            draw.rectangle([190, 130, 210, 140], fill=(192, 192, 192))

def draw_realistic_food_contents(draw, food_type, analysis):
    """Draw realistic food contents"""
    
    # Food colors based on ingredients
    food_colors = {
        'chicken': (255, 140, 0),      # Dark orange
        'beef': (139, 69, 19),         # Brown
        'salmon': (255, 105, 180),     # Hot pink
        'turkey': (205, 133, 63),      # Peru
        'fish': (70, 130, 180),        # Steel blue
        'vegetable': (34, 139, 34),    # Forest green
        'grain': (255, 215, 0),        # Gold
    }
    
    # Determine primary food color
    primary_color = (255, 140, 0)  # Default orange
    for ingredient in analysis['ingredients']:
        if ingredient in food_colors:
            primary_color = food_colors[ingredient]
            break
    
    # Draw food pieces
    food_count = min(25, max(10, analysis['stock'] // 2))
    for i in range(food_count):
        x = random.randint(110, 290)
        y = random.randint(150, 250)
        size = random.randint(3, 8)
        
        # Vary colors slightly for realism
        color_variation = tuple(int(primary_color[j] + random.randint(-20, 20)) for j in range(3))
        color_variation = tuple(max(0, min(255, c)) for c in color_variation)
        
        draw.ellipse([x, y, x + size, y + size], fill=color_variation)

def draw_realistic_serving_suggestion(draw, analysis):
    """Draw realistic serving suggestion"""
    
    # Determine serving size based on target size
    serving_sizes = {
        'small': '1/2 cup',
        'medium': '1 cup',
        'large': '2 cups',
        'all_sizes': '1-2 cups'
    }
    
    serving_size = serving_sizes.get(analysis['target_size'], '1 cup')
    
    try:
        font = ImageFont.truetype("arial.ttf", 12)
    except:
        font = ImageFont.load_default()
    
    draw.text((10, 300), f"Serving: {serving_size}", fill=(100, 100, 100), font=font)

def draw_realistic_nutrition_info(draw, analysis):
    """Draw realistic nutrition information"""
    
    try:
        font = ImageFont.truetype("arial.ttf", 10)
    except:
        font = ImageFont.load_default()
    
    # Basic nutrition info
    nutrition_text = "Protein: 25% | Fat: 15% | Fiber: 4%"
    draw.text((10, 320), nutrition_text, fill=(100, 100, 100), font=font)

def draw_realistic_branding(draw, analysis):
    """Draw realistic branding"""
    
    if analysis['brand_positioning'] == 'premium_brand':
        # Add premium brand elements
        draw.text((350, 10), "⭐", fill=(255, 215, 0), font=ImageFont.truetype("arial.ttf", 16))
    elif analysis['brand_positioning'] == 'luxury':
        # Add luxury brand elements
        draw.text((340, 10), "⭐⭐", fill=(255, 215, 0), font=ImageFont.truetype("arial.ttf", 16))

def draw_realistic_product_info(draw, analysis):
    """Draw realistic product information"""
    
    try:
        title_font = ImageFont.truetype("arial.ttf", 18)
        subtitle_font = ImageFont.truetype("arial.ttf", 12)
        price_font = ImageFont.truetype("arial.ttf", 16)
    except:
        title_font = ImageFont.load_default()
        subtitle_font = ImageFont.load_default()
        price_font = ImageFont.load_default()
    
    # Product name
    text = analysis['name'][:25]
    text_width = title_font.getlength(text)
    x = (400 - text_width) / 2
    y = 340
    draw.text((x, y), text, fill=(0, 0, 0), font=title_font)
    
    # Category
    cat_text = analysis['category'][:20]
    cat_width = subtitle_font.getlength(cat_text)
    cat_x = (400 - cat_width) / 2
    draw.text((cat_x, y + 25), cat_text, fill=(100, 100, 100), font=subtitle_font)
    
    # Price with realistic formatting
    price_text = f"${analysis['price']:.2f}"
    if analysis['quality_tier'] == 'luxury':
        price_color = (128, 0, 128)  # Purple
    elif analysis['quality_tier'] == 'premium':
        price_color = (0, 128, 0)    # Green
    else:
        price_color = (0, 0, 0)      # Black
    
    price_width = price_font.getlength(price_text)
    price_x = (400 - price_width) / 2
    draw.text((price_x, y + 45), price_text, fill=price_color, font=price_font)

# Additional realistic drawing functions for other product types...
def determine_food_type(analysis):
    """Determine specific food type"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if any(word in text for word in ['dry', 'kibble', 'crunch']):
        return 'dry_food'
    elif any(word in text for word in ['wet', 'canned', 'pouch']):
        return 'wet_food'
    elif any(word in text for word in ['treat', 'snack']):
        return 'treat'
    else:
        return 'dry_food'  # Default

def determine_toy_type(analysis):
    """Determine specific toy type"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if any(word in text for word in ['ball', 'throw', 'fetch']):
        return 'ball'
    elif any(word in text for word in ['feather', 'wand', 'teaser']):
        return 'feather_toy'
    elif any(word in text for word in ['rope', 'tug', 'pull']):
        return 'rope_toy'
    else:
        return 'general_toy'

def determine_accessory_type(analysis):
    """Determine specific accessory type"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if any(word in text for word in ['collar', 'leash', 'harness']):
        return 'collar'
    elif any(word in text for word in ['bed', 'mat', 'cushion']):
        return 'bed'
    elif any(word in text for word in ['carrier', 'crate', 'kennel']):
        return 'carrier'
    else:
        return 'general_accessory'

def determine_medicine_type(analysis):
    """Determine specific medicine type"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if any(word in text for word in ['supplement', 'vitamin', 'mineral']):
        return 'supplement'
    elif any(word in text for word in ['shampoo', 'wash', 'clean']):
        return 'topical'
    elif any(word in text for word in ['pill', 'tablet', 'capsule']):
        return 'oral_medication'
    else:
        return 'general_medicine'

def determine_grooming_type(analysis):
    """Determine specific grooming type"""
    
    text = f"{analysis['name']} {analysis['description']}".lower()
    
    if any(word in text for word in ['shampoo', 'wash', 'clean']):
        return 'shampoo'
    elif any(word in text for word in ['brush', 'comb', 'groom']):
        return 'brush'
    elif any(word in text for word in ['wipe', 'cloth', 'towel']):
        return 'wipes'
    else:
        return 'general_grooming'

# Placeholder functions for other realistic drawing elements
def draw_realistic_toy(draw, toy_type, animal_type, quality_tier, analysis):
    """Draw realistic toy"""
    # Implementation would go here
    pass

def draw_realistic_play_context(draw, analysis):
    """Draw realistic play context"""
    # Implementation would go here
    pass

def draw_realistic_safety_info(draw, analysis):
    """Draw realistic safety information"""
    # Implementation would go here
    pass

def draw_realistic_accessory(draw, accessory_type, animal_type, quality_tier, analysis):
    """Draw realistic accessory"""
    # Implementation would go here
    pass

def draw_realistic_usage_context(draw, analysis):
    """Draw realistic usage context"""
    # Implementation would go here
    pass

def draw_realistic_sizing_info(draw, analysis):
    """Draw realistic sizing information"""
    # Implementation would go here
    pass

def draw_realistic_medicine(draw, medicine_type, quality_tier, analysis):
    """Draw realistic medicine"""
    # Implementation would go here
    pass

def draw_realistic_medical_info(draw, analysis):
    """Draw realistic medical information"""
    # Implementation would go here
    pass

def draw_realistic_dosage_info(draw, analysis):
    """Draw realistic dosage information"""
    # Implementation would go here
    pass

def draw_realistic_grooming_product(draw, grooming_type, quality_tier, analysis):
    """Draw realistic grooming product"""
    # Implementation would go here
    pass

def draw_realistic_usage_instructions(draw, analysis):
    """Draw realistic usage instructions"""
    # Implementation would go here
    pass

def draw_realistic_generic_product(draw, quality_tier, analysis):
    """Draw realistic generic product"""
    # Implementation would go here
    pass

def save_realistic_image(img):
    """Save realistic image with enhancement"""
    
    # Apply subtle enhancement for realism
    enhancer = ImageEnhance.Sharpness(img)
    img = enhancer.enhance(1.1)
    
    # Apply subtle blur for more realistic look
    img = img.filter(ImageFilter.SMOOTH)
    
    # Save to BytesIO
    img_bytes = BytesIO()
    img.save(img_bytes, format='JPEG', quality=92)
    img_bytes.seek(0)
    
    return img_bytes

def create_realistic_product_images():
    """Create highly realistic images for all products"""
    print("Creating highly realistic contextual product images...")
    
    products = Product.objects.all()
    
    for product in products:
        print(f"Analyzing product: {product.name}")
        
        image_bytes = create_realistic_product_image(product)
        
        # Save image to media directory
        media_dir = 'media/realistic_product_images'
        os.makedirs(media_dir, exist_ok=True)
        
        # Create filename with detailed context
        quality_tier = determine_quality_tier({
            'price': float(product.price),
            'is_featured': product.is_featured,
            'rating': product.get_average_rating(),
            'stock': product.stock_quantity
        })
        
        filename = f"realistic_{product.name.lower().replace(' ', '_').replace('/', '_')}_{quality_tier}_{product.id}.jpg"
        filepath = os.path.join(media_dir, filename)
        
        # Save image
        with open(filepath, 'wb') as f:
            f.write(image_bytes.getvalue())
        
        # Update product image field
        product.image = f'realistic_product_images/{filename}'
        product.save()
        
        print(f"Created realistic image for {product.name} (Quality: {quality_tier})")
    
    print(f"Realistic contextual images created for {products.count()} products!")

if __name__ == '__main__':
    create_realistic_product_images()
