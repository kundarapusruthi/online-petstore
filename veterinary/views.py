from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime, timedelta
from .models import VeterinaryDoctor, Appointment, MedicalRecord, ConsultationChat, ChatMessage, DoctorAvailability
from users.models import Pet
from .forms import AppointmentForm, MedicalRecordForm

def doctor_list(request):
    doctors = VeterinaryDoctor.objects.filter(is_available=True)
    context = {
        'doctors': doctors,
    }
    return render(request, 'veterinary/doctor_list.html', context)

def doctor_detail(request, pk):
    doctor = get_object_or_404(VeterinaryDoctor, pk=pk, is_available=True)
    availabilities = DoctorAvailability.objects.filter(doctor=doctor, is_available=True)
    
    context = {
        'doctor': doctor,
        'availabilities': availabilities,
    }
    return render(request, 'veterinary/doctor_detail.html', context)

@login_required
def appointment_list(request):
    appointments = Appointment.objects.filter(patient__owner=request.user).order_by('-appointment_date')
    context = {
        'appointments': appointments,
    }
    return render(request, 'veterinary/appointment_list.html', context)

@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST, user=request.user)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.consultation_fee = appointment.doctor.consultation_fee
            appointment.status = 'scheduled'
            appointment.save()
            
            # Create consultation chat room
            ConsultationChat.objects.create(appointment=appointment)
            
            messages.success(request, f'Appointment booked successfully with Dr. {appointment.doctor.user.last_name}! Please arrive 10 minutes before your appointment.')
            return redirect('veterinary:appointment_detail', pk=appointment.pk)
    else:
        form = AppointmentForm(user=request.user)
    
    # Get user's pets and available doctors for sidebar
    user_pets = Pet.objects.filter(owner=request.user)
    doctors = VeterinaryDoctor.objects.filter(verification_status='verified', is_available=True)
    
    context = {
        'form': form,
        'user_pets': user_pets,
        'doctors': doctors,
    }
    return render(request, 'veterinary/book_appointment.html', context)

@login_required
def consultation_chat(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, patient__owner=request.user)
    
    # Get or create consultation chat
    chat, created = ConsultationChat.objects.get_or_create(appointment=appointment)
    
    # Get chat messages
    chat_messages = ChatMessage.objects.filter(chat=chat).order_by('created_at')
    
    context = {
        'appointment': appointment,
        'chat': chat,
        'chat_messages': chat_messages,
    }
    return render(request, 'veterinary/consultation_chat.html', context)

@login_required
def appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, patient__owner=request.user)
    medical_records = MedicalRecord.objects.filter(pet=appointment.patient).order_by('-created_at')
    
    context = {
        'appointment': appointment,
        'medical_records': medical_records,
    }
    return render(request, 'veterinary/appointment_detail.html', context)

@login_required
def cancel_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, patient__owner=request.user)
    
    if appointment.status in ['scheduled', 'confirmed']:
        appointment.status = 'cancelled'
        appointment.save()
        messages.success(request, 'Appointment cancelled successfully.')
    else:
        messages.error(request, 'This appointment cannot be cancelled.')
    
    return redirect('veterinary:appointment_list')

@login_required
def consultation_chat(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, patient__owner=request.user)
    
    # Create or get chat
    chat, created = ConsultationChat.objects.get_or_create(appointment=appointment)
    
    if request.method == 'POST':
        message_text = request.POST.get('message')
        if message_text:
            ChatMessage.objects.create(
                chat=chat,
                sender=request.user,
                message=message_text
            )
            messages.success(request, 'Message sent!')
    
    messages = ChatMessage.objects.filter(chat=chat).order_by('timestamp')
    
    context = {
        'appointment': appointment,
        'chat': chat,
        'messages': messages,
    }
    return render(request, 'veterinary/consultation_chat.html', context)

@login_required
def medical_history(request):
    pets = Pet.objects.filter(owner=request.user)
    medical_records = MedicalRecord.objects.filter(pet__in=pets).order_by('-created_at')
    
    context = {
        'medical_records': medical_records,
        'pets': pets,
    }
    return render(request, 'veterinary/medical_history.html', context)

@login_required
def vaccination_records(request):
    pets = Pet.objects.filter(owner=request.user)
    vaccinations = []
    
    for pet in pets:
        vaccinations.extend(pet.vaccinations.all())
    
    vaccinations.sort(key=lambda x: x.vaccination_date, reverse=True)
    
    context = {
        'vaccinations': vaccinations,
        'pets': pets,
    }
    return render(request, 'veterinary/vaccination_records.html', context)

def get_available_slots(request):
    """AJAX endpoint to get available time slots for a doctor on a specific date"""
    doctor_id = request.GET.get('doctor_id')
    date_str = request.GET.get('date')
    
    if not doctor_id or not date_str:
        return JsonResponse({'error': 'Missing parameters'})
    
    try:
        doctor = VeterinaryDoctor.objects.get(pk=doctor_id)
        date = datetime.strptime(date_str, '%Y-%m-%d').date()
        
        # Get doctor's availability for that day of week
        day_of_week = date.weekday()
        availabilities = DoctorAvailability.objects.filter(
            doctor=doctor, 
            day_of_week=day_of_week, 
            is_available=True
        )
        
        available_slots = []
        for availability in availabilities:
            # Generate 30-minute slots
            current_time = datetime.combine(date, availability.start_time)
            end_time = datetime.combine(date, availability.end_time)
            
            while current_time < end_time:
                slot_time = current_time.time()
                # Check if slot is already booked
                is_booked = Appointment.objects.filter(
                    doctor=doctor,
                    appointment_date__date=date,
                    appointment_date__time=slot_time,
                    status__in=['scheduled', 'confirmed', 'in_progress']
                ).exists()
                
                if not is_booked:
                    available_slots.append({
                        'time': slot_time.strftime('%H:%M'),
                        'display': slot_time.strftime('%I:%M %p')
                    })
                
                current_time += timedelta(minutes=30)
        
        return JsonResponse({'available_slots': available_slots})
    
    except (VeterinaryDoctor.DoesNotExist, ValueError):
        return JsonResponse({'error': 'Invalid parameters'})
