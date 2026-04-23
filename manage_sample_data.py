#!/usr/bin/env python
import os
import django
from decimal import Decimal
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from django.contrib.auth import get_user_model
from store.models import Category, Product, ProductReview
from users.models import UserProfile, Pet
from veterinary.models import VeterinaryDoctor, DoctorAvailability, Appointment
from admin_dashboard.models import FAQ, Testimonial

User = get_user_model()

def create_sample_data():
    print("Creating sample data...")
    
    # Create categories
    categories_data = [
        {'name': 'Dog Food', 'description': 'Nutritious food for dogs of all breeds and sizes'},
        {'name': 'Cat Food', 'description': 'Premium cat food for optimal health'},
        {'name': 'Toys', 'description': 'Fun and engaging toys for pets'},
        {'name': 'Accessories', 'description': 'Collars, leashes, beds and more'},
        {'name': 'Medicines', 'description': 'Pet medications and supplements'},
        {'name': 'Grooming', 'description': 'Grooming supplies and tools'},
    ]
    
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        if created:
            print(f"Created category: {category.name}")
    
    # Create sample products
    products_data = [
        {
            'name': 'Premium Dog Food - Chicken Recipe',
            'description': 'High-quality dog food made with real chicken, perfect for adult dogs. Contains essential nutrients for optimal health.',
            'price': Decimal('29.99'),
            'category': Category.objects.get(name='Dog Food'),
            'product_type': 'food',
            'stock_quantity': 50,
            'is_featured': True,
        },
        {
            'name': 'Interactive Cat Toy - Feather Wand',
            'description': 'Engaging feather wand toy that provides hours of entertainment for your cat. Natural feathers and durable construction.',
            'price': Decimal('12.99'),
            'category': Category.objects.get(name='Toys'),
            'product_type': 'toys',
            'stock_quantity': 30,
            'is_featured': True,
        },
        {
            'name': 'Comfort Pet Bed - Medium',
            'description': 'Ultra-soft pet bed with memory foam filling. Machine washable cover for easy cleaning.',
            'price': Decimal('45.99'),
            'category': Category.objects.get(name='Accessories'),
            'product_type': 'accessories',
            'stock_quantity': 15,
            'is_featured': False,
        },
        {
            'name': 'Cat Food - Salmon Formula',
            'description': 'Premium cat food with real salmon. Rich in omega-3 fatty acids for healthy skin and coat.',
            'price': Decimal('24.99'),
            'category': Category.objects.get(name='Cat Food'),
            'product_type': 'food',
            'stock_quantity': 40,
            'is_featured': True,
        },
        {
            'name': 'Pet Shampoo - Hypoallergenic',
            'description': 'Gentle, hypoallergenic shampoo suitable for pets with sensitive skin. pH-balanced formula.',
            'price': Decimal('15.99'),
            'category': Category.objects.get(name='Grooming'),
            'product_type': 'grooming',
            'stock_quantity': 25,
            'is_featured': False,
        },
        {
            'name': 'Joint Supplement for Dogs',
            'description': 'Glucosamine and chondroitin supplement to support joint health in senior dogs.',
            'price': Decimal('35.99'),
            'category': Category.objects.get(name='Medicines'),
            'product_type': 'medicines',
            'stock_quantity': 20,
            'is_featured': False,
        },
    ]
    
    for prod_data in products_data:
        product, created = Product.objects.get_or_create(
            name=prod_data['name'],
            defaults=prod_data
        )
        if created:
            print(f"Created product: {product.name}")
    
    # Create sample users and pets
    sample_users = [
        {'username': 'john_doe', 'email': 'john@example.com', 'first_name': 'John', 'last_name': 'Doe'},
        {'username': 'jane_smith', 'email': 'jane@example.com', 'first_name': 'Jane', 'last_name': 'Smith'},
    ]
    
    for user_data in sample_users:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'email': user_data['email'],
                'first_name': user_data['first_name'],
                'last_name': user_data['last_name'],
                'is_customer': True,
            }
        )
        if created:
            user.set_password('password123')
            user.save()
            UserProfile.objects.create(user=user)
            print(f"Created user: {user.username}")
            
            # Create pets for each user
            pets_data = [
                {'name': 'Max', 'species': 'Dog', 'breed': 'Golden Retriever', 'age': 3},
                {'name': 'Luna', 'species': 'Cat', 'breed': 'Persian', 'age': 2},
            ]
            
            for pet_data in pets_data:
                pet, created = Pet.objects.get_or_create(
                    name=pet_data['name'],
                    owner=user,
                    defaults=pet_data
                )
                if created:
                    print(f"Created pet: {pet.name}")
    
    # Create veterinary doctor
    doctor_user, created = User.objects.get_or_create(
        username='dr_wilson',
        defaults={
            'email': 'drwilson@example.com',
            'first_name': 'Robert',
            'last_name': 'Wilson',
            'is_veterinary_doctor': True,
            'is_customer': False,
        }
    )
    if created:
        doctor_user.set_password('password123')
        doctor_user.save()
        UserProfile.objects.create(user=doctor_user)
        
        doctor = VeterinaryDoctor.objects.create(
            user=doctor_user,
            license_number='VET12345',
            specialization='Small Animal Medicine',
            experience_years=10,
            consultation_fee=Decimal('75.00'),
            bio='Dr. Wilson has over 10 years of experience in small animal medicine and surgery.'
        )
        print(f"Created veterinary doctor: {doctor.user.get_full_name()}")
        
        # Create doctor availability
        for day in range(5):  # Monday to Friday
            DoctorAvailability.objects.create(
                doctor=doctor,
                day_of_week=day,
                start_time=datetime.strptime('09:00', '%H:%M').time(),
                end_time=datetime.strptime('17:00', '%H:%M').time()
            )
    
    # Create sample FAQs
    faqs_data = [
        {
            'question': 'What payment methods do you accept?',
            'answer': 'We accept all major credit cards, debit cards, and PayPal. All transactions are secured with SSL encryption.'
        },
        {
            'question': 'How long does delivery take?',
            'answer': 'Standard delivery takes 3-5 business days. Express delivery (1-2 business days) is available for an additional fee.'
        },
        {
            'question': 'Can I return products if my pet doesn\'t like them?',
            'answer': 'Yes, we offer a 30-day return policy for unopened products. Food items can be returned within 14 days if unopened.'
        },
    ]
    
    for faq_data in faqs_data:
        faq, created = FAQ.objects.get_or_create(
            question=faq_data['question'],
            defaults={'answer': faq_data['answer']}
        )
        if created:
            print(f"Created FAQ: {faq.question[:30]}...")
    
    # Create sample testimonials
    john_user = User.objects.get(username='john_doe')
    testimonial, created = Testimonial.objects.get_or_create(
        user=john_user,
        defaults={
            'pet_name': 'Max',
            'rating': 5,
            'testimonial_text': 'Excellent service! The products are high-quality and delivery was fast. Max loves his new bed!',
            'is_approved': True,
        }
    )
    if created:
        print(f"Created testimonial from {testimonial.user.username}")
    
    print("Sample data creation completed!")

if __name__ == '__main__':
    create_sample_data()
