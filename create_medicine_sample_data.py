#!/usr/bin/env python
import os
import django
from datetime import datetime, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from pharmacy.models import MedicineCategory, Medicine, PrescriptionOrder, PrescriptionOrderItem, DeliveryTracking
from users.models import User
from veterinary.models import VeterinaryDoctor
from decimal import Decimal

def create_medicine_sample_data():
    print("Creating medicine sample data...")
    
    # Create medicine categories
    categories_data = [
        {'name': 'Antibiotics', 'description': 'Antibiotic medications for bacterial infections'},
        {'name': 'Anti-inflammatory', 'description': 'Medications to reduce inflammation and pain'},
        {'name': 'Vaccines', 'description': 'Vaccinations for disease prevention'},
        {'name': 'Parasite Control', 'description': 'Medications for flea, tick, and worm control'},
        {'name': 'Vitamins & Supplements', 'description': 'Nutritional supplements and vitamins'},
        {'name': 'Digestive Health', 'description': 'Medications for digestive issues'},
    ]
    
    for cat_data in categories_data:
        category, created = MedicineCategory.objects.get_or_create(
            name=cat_data['name'],
            defaults={'description': cat_data['description']}
        )
        if created:
            print(f"Created medicine category: {category.name}")
    
    # Create sample medicines
    medicines_data = [
        {
            'name': 'Amoxicillin 500mg',
            'generic_name': 'Amoxicillin Trihydrate',
            'description': 'Broad-spectrum antibiotic for bacterial infections in dogs and cats.',
            'category': MedicineCategory.objects.get(name='Antibiotics'),
            'medicine_type': 'capsule',
            'prescription_type': 'prescription_required',
            'manufacturer': 'PetPharma Inc.',
            'strength': '500mg',
            'unit_price': Decimal('15.99'),
            'stock_quantity': 100,
            'expiry_date': datetime.now().date() + timedelta(days=365),
            'storage_conditions': 'Store at room temperature, protect from moisture',
            'side_effects': 'Nausea, vomiting, diarrhea, allergic reactions',
            'contraindications': 'Known penicillin allergy',
            'dosage_instructions': 'Give with food, complete full course as prescribed',
        },
        {
            'name': 'Carprofen 75mg',
            'generic_name': 'Carprofen',
            'description': 'NSAID for pain relief and inflammation in dogs.',
            'category': MedicineCategory.objects.get(name='Anti-inflammatory'),
            'medicine_type': 'tablet',
            'prescription_type': 'prescription_required',
            'manufacturer': 'VetCare Solutions',
            'strength': '75mg',
            'unit_price': Decimal('22.50'),
            'stock_quantity': 50,
            'expiry_date': datetime.now().date() + timedelta(days=730),
            'storage_conditions': 'Store in a cool, dry place',
            'side_effects': 'GI upset, kidney effects, liver effects',
            'contraindications': 'Liver or kidney disease, pregnancy',
            'dosage_instructions': 'Give with food, monitor for side effects',
        },
        {
            'name': 'DHPP Vaccine',
            'generic_name': 'Distemper-Hepatitis-Parainfluenza-Parvovirus',
            'description': 'Combination vaccine for core canine diseases.',
            'category': MedicineCategory.objects.get(name='Vaccines'),
            'medicine_type': 'injection',
            'prescription_type': 'prescription_required',
            'manufacturer': 'VaxTech Laboratories',
            'strength': '1ml dose',
            'unit_price': Decimal('35.00'),
            'stock_quantity': 25,
            'expiry_date': datetime.now().date() + timedelta(days=180),
            'storage_conditions': 'Refrigerate at 2-8°C, do not freeze',
            'side_effects': 'Mild fever, lethargy, local swelling',
            'contraindications': 'Immunosuppression, pregnancy',
            'dosage_instructions': 'Subcutaneous injection, repeat annually',
        },
        {
            'name': 'Fipronil Spot-On',
            'generic_name': 'Fipronil',
            'description': 'Topical flea and tick treatment for dogs and cats.',
            'category': MedicineCategory.objects.get(name='Parasite Control'),
            'medicine_type': 'liquid',
            'prescription_type': 'over_the_counter',
            'manufacturer': 'ParasiteGuard',
            'strength': '0.5ml',
            'unit_price': Decimal('18.75'),
            'stock_quantity': 75,
            'expiry_date': datetime.now().date() + timedelta(days=1095),
            'storage_conditions': 'Store at room temperature',
            'side_effects': 'Local skin irritation, salivation',
            'contraindications': 'Puppies under 8 weeks, sick animals',
            'dosage_instructions': 'Apply to skin between shoulder blades, monthly',
        },
        {
            'name': 'Omega-3 Fish Oil',
            'generic_name': 'EPA/DHA',
            'description': 'Omega-3 fatty acid supplement for skin, coat, and joint health.',
            'category': MedicineCategory.objects.get(name='Vitamins & Supplements'),
            'medicine_type': 'liquid',
            'prescription_type': 'over_the_counter',
            'manufacturer': 'NutriPet',
            'strength': '1000mg/ml',
            'unit_price': Decimal('12.99'),
            'stock_quantity': 200,
            'expiry_date': datetime.now().date() + timedelta(days=730),
            'storage_conditions': 'Refrigerate after opening',
            'side_effects': 'Fishy breath, GI upset at high doses',
            'contraindications': 'Bleeding disorders',
            'dosage_instructions': 'Mix with food, 1ml per 10kg body weight',
        },
        {
            'name': 'Metronidazole 250mg',
            'generic_name': 'Metronidazole',
            'description': 'Antibiotic and antiprotozoal for gastrointestinal infections.',
            'category': MedicineCategory.objects.get(name='Digestive Health'),
            'medicine_type': 'tablet',
            'prescription_type': 'prescription_required',
            'manufacturer': 'GastroHealth Pharma',
            'strength': '250mg',
            'unit_price': Decimal('8.50'),
            'stock_quantity': 150,
            'expiry_date': datetime.now().date() + timedelta(days=540),
            'storage_conditions': 'Store at room temperature',
            'side_effects': 'Neurological effects at high doses, metallic taste',
            'contraindications': 'Pregnancy, liver disease',
            'dosage_instructions': 'Give with food, monitor for neurological signs',
        },
    ]
    
    for med_data in medicines_data:
        medicine, created = Medicine.objects.get_or_create(
            name=med_data['name'],
            defaults=med_data
        )
        if created:
            print(f"Created medicine: {medicine.name}")
    
    # Create a sample prescription order
    user = User.objects.filter(is_customer=True).first()
    doctor = VeterinaryDoctor.objects.filter(verification_status='verified').first()
    
    if user and doctor:
        prescription_order, created = PrescriptionOrder.objects.get_or_create(
            user=user,
            doctor=doctor,
            defaults={
                'additional_notes': 'Patient showing signs of bacterial infection',
                'status': 'verified',
                'payment_status': True,
                'verified_by': User.objects.filter(is_staff=True).first(),
                'verified_date': datetime.now(),
            }
        )
        
        if created:
            # Add some medicine items
            amoxicillin = Medicine.objects.get(name='Amoxicillin 500mg')
            PrescriptionOrderItem.objects.create(
                prescription_order=prescription_order,
                medicine=amoxicillin,
                quantity=14,
                dosage_instructions='1 capsule twice daily with food for 7 days'
            )
            
            # Calculate total
            prescription_order.calculate_total()
            
            # Create delivery tracking
            import uuid
            tracking = DeliveryTracking.objects.create(
                order=prescription_order,
                tracking_number=f"TRK{uuid.uuid4().hex[:10].upper()}",
                delivery_address=user.address or "123 Main St, City, State",
                estimated_delivery=datetime.now().date() + timedelta(days=3)
            )
            
            print(f"Created sample prescription order: {prescription_order.id}")
    
    print("Medicine sample data creation completed!")

if __name__ == '__main__':
    create_medicine_sample_data()
