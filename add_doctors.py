#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'petstore_vet.settings')
django.setup()

from django.contrib.auth import get_user_model
from veterinary.models import VeterinaryDoctor, DoctorAvailability
from datetime import datetime, timedelta

User = get_user_model()

def create_sample_doctors():
    """Create sample veterinary doctors for appointment booking"""
    
    doctors_data = [
        {
            'username': 'dr_sarah_wilson',
            'email': 'sarah.wilson@petcare.com',
            'first_name': 'Sarah',
            'last_name': 'Wilson',
            'specialization': 'Small Animal Medicine',
            'experience_years': 12,
            'consultation_fee': 75.00,
            'education': 'DVM - Cornell University',
            'bio': 'Dr. Wilson specializes in small animal internal medicine with over 12 years of experience.'
        },
        {
            'username': 'dr_michael_chen',
            'email': 'michael.chen@petcare.com',
            'first_name': 'Michael',
            'last_name': 'Chen',
            'specialization': 'Surgery',
            'experience_years': 8,
            'consultation_fee': 120.00,
            'education': 'DVM - UC Davis School of Veterinary Medicine',
            'bio': 'Dr. Chen is a board-certified veterinary surgeon specializing in orthopedic and soft tissue surgery.'
        },
        {
            'username': 'dr_emily_rodriguez',
            'email': 'emily.rodriguez@petcare.com',
            'first_name': 'Emily',
            'last_name': 'Rodriguez',
            'specialization': 'Emergency Medicine',
            'experience_years': 6,
            'consultation_fee': 95.00,
            'education': 'DVM - Texas A&M University',
            'bio': 'Dr. Rodriguez specializes in emergency and critical care medicine, available 24/7 for emergencies.'
        },
        {
            'username': 'dr_james_patel',
            'email': 'james.patel@petcare.com',
            'first_name': 'James',
            'last_name': 'Patel',
            'specialization': 'Dentistry',
            'experience_years': 10,
            'consultation_fee': 85.00,
            'education': 'DVM - University of Pennsylvania',
            'bio': 'Dr. Patel focuses on veterinary dentistry and oral surgery for companion animals.'
        },
        {
            'username': 'dr_lisa_anderson',
            'email': 'lisa.anderson@petcare.com',
            'first_name': 'Lisa',
            'last_name': 'Anderson',
            'specialization': 'Dermatology',
            'experience_years': 7,
            'consultation_fee': 65.00,
            'education': 'DVM - Colorado State University',
            'bio': 'Dr. Anderson specializes in veterinary dermatology, treating skin conditions and allergies.'
        },
        {
            'username': 'dr_david_kumar',
            'email': 'david.kumar@petcare.com',
            'first_name': 'David',
            'last_name': 'Kumar',
            'specialization': 'General Practice',
            'experience_years': 15,
            'consultation_fee': 55.00,
            'education': 'DVM - Michigan State University',
            'bio': 'Dr. Kumar provides comprehensive general practice care for all companion animals.'
        }
    ]
    
    print("Creating sample veterinary doctors...")
    
    for doctor_data in doctors_data:
        # Create user account for the doctor
        user, created = User.objects.get_or_create(
            username=doctor_data['username'],
            defaults={
                'email': doctor_data['email'],
                'first_name': doctor_data['first_name'],
                'last_name': doctor_data['last_name'],
                'is_veterinary_doctor': True,
                'is_customer': False,
            }
        )
        
        if created:
            user.set_password('password123')
            user.save()
            print(f"Created user account for {doctor_data['first_name']} {doctor_data['last_name']}")
        else:
            print(f"User account already exists for {doctor_data['first_name']} {doctor_data['last_name']}")
        
        # Create veterinary doctor profile
        doctor, created = VeterinaryDoctor.objects.get_or_create(
            user=user,
            defaults={
                'specialization': doctor_data['specialization'],
                'experience_years': doctor_data['experience_years'],
                'consultation_fee': doctor_data['consultation_fee'],
                'bio': doctor_data['bio'],
                'verification_status': 'verified',
                'is_available': True,
                'license_number': f"VET{doctor_data['username'].upper()[-3:]}{datetime.now().year}{User.objects.count()}",
                'emergency_available': True,
            }
        )
        
        if created:
            print(f"Created veterinary doctor profile for Dr. {doctor_data['first_name']} {doctor_data['last_name']}")
            
            # Create doctor availability schedule
            create_doctor_availability(doctor)
        else:
            print(f"Veterinary doctor profile already exists for Dr. {doctor_data['first_name']} {doctor_data['last_name']}")
    
    print(f"\nTotal doctors created: {VeterinaryDoctor.objects.count()}")
    print("Sample veterinary doctors added successfully!")

def create_doctor_availability(doctor):
    """Create weekly availability schedule for a doctor"""
    
    # Create availability for each day of the week
    # 0=Monday, 1=Tuesday, 2=Wednesday, 3=Thursday, 4=Friday, 5=Saturday, 6=Sunday
    
    # Different schedules for different doctors
    if doctor.user.username in ['dr_michael_chen', 'dr_lisa_anderson']:
        # These doctors work Monday-Friday only
        work_days = [0, 1, 2, 3, 4]  # Monday-Friday
    else:
        # Other doctors work all week
        work_days = [0, 1, 2, 3, 4, 5, 6]  # Monday-Sunday
    
    for day_of_week in work_days:
        # Create time slots for each day
        time_slots = [
            (9, 0),   # 9:00 AM
            (10, 0),  # 10:00 AM
            (11, 0),  # 11:00 AM
            (14, 0),  # 2:00 PM
            (15, 0),  # 3:00 PM
            (16, 0),  # 4:00 PM
        ]
        
        for hour, minute in time_slots:
            start_time = datetime.min.time().replace(hour=hour, minute=minute)
            end_time = (datetime.combine(datetime.min.date(), start_time) + timedelta(hours=1)).time()
            
            DoctorAvailability.objects.get_or_create(
                doctor=doctor,
                day_of_week=day_of_week,
                start_time=start_time,
                end_time=end_time,
                defaults={'is_available': True}
            )
    
    print(f"Created availability schedule for Dr. {doctor.user.first_name} {doctor.user.last_name}")

if __name__ == '__main__':
    create_sample_doctors()
