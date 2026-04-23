from django.db import models
from django.contrib.auth import get_user_model
from users.models import Pet

User = get_user_model()

class VeterinaryDoctor(models.Model):
    VERIFICATION_STATUS = [
        ('pending', 'Pending Verification'),
        ('verified', 'Verified'),
        ('rejected', 'Rejected'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    license_number = models.CharField(max_length=50, unique=True)
    specialization = models.CharField(max_length=100)
    experience_years = models.PositiveIntegerField()
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)
    bio = models.TextField()
    profile_picture = models.ImageField(upload_to='doctor_images/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    verification_status = models.CharField(max_length=20, choices=VERIFICATION_STATUS, default='pending')
    verification_documents = models.FileField(upload_to='doctor_documents/', blank=True, null=True)
    verified_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='verified_doctors')
    verified_date = models.DateTimeField(null=True, blank=True)
    rejection_reason = models.TextField(blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    consultation_count = models.PositiveIntegerField(default=0)
    emergency_available = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name} - {self.specialization}"
    
    def get_average_rating(self):
        appointments = self.appointment_set.filter(status='completed')
        if appointments.exists():
            ratings = []
            for appointment in appointments:
                # Assuming we have a rating field in appointment or review
                ratings.append(4.0)  # Placeholder - would come from actual ratings
            return sum(ratings) / len(ratings)
        return 0.0

class DoctorAvailability(models.Model):
    doctor = models.ForeignKey(VeterinaryDoctor, on_delete=models.CASCADE, related_name='availabilities')
    day_of_week = models.IntegerField(choices=[(i, i) for i in range(7)])  # 0=Monday, 6=Sunday
    start_time = models.TimeField()
    end_time = models.TimeField()
    is_available = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.doctor} - {self.get_day_of_week_display()}"

class Appointment(models.Model):
    CONSULTATION_TYPES = [
        ('regular', 'Regular Consultation'),
        ('emergency', 'Emergency Consultation'),
        ('follow_up', 'Follow-up Consultation'),
    ]
    
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('confirmed', 'Confirmed'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]
    
    patient = models.ForeignKey(Pet, on_delete=models.CASCADE)
    doctor = models.ForeignKey(VeterinaryDoctor, on_delete=models.CASCADE)
    appointment_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    consultation_type = models.CharField(max_length=20, choices=CONSULTATION_TYPES, default='regular')
    symptoms = models.TextField(help_text="Describe the symptoms or reason for visit")
    notes = models.TextField(blank=True)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2)
    payment_status = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Video consultation fields
    video_call_link = models.URLField(blank=True, null=True)
    video_call_started_at = models.DateTimeField(null=True, blank=True)
    video_call_ended_at = models.DateTimeField(null=True, blank=True)
    video_call_duration = models.DurationField(null=True, blank=True)
    
    # Rating and feedback
    rating = models.PositiveIntegerField(choices=[(i, i) for i in range(1, 6)], null=True, blank=True)
    feedback = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"Appointment: {self.patient.name} with Dr. {self.doctor.user.last_name} on {self.appointment_date}"
    
    def save(self, *args, **kwargs):
        if self.video_call_started_at and self.video_call_ended_at:
            self.video_call_duration = self.video_call_ended_at - self.video_call_started_at
        super().save(*args, **kwargs)

class MedicalRecord(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='medical_records')
    doctor = models.ForeignKey(VeterinaryDoctor, on_delete=models.CASCADE)
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, blank=True, null=True)
    diagnosis = models.TextField()
    treatment = models.TextField()
    prescription = models.TextField(blank=True)
    follow_up_date = models.DateField(blank=True, null=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    temperature = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    heart_rate = models.PositiveIntegerField(blank=True, null=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Medical Record: {self.pet.name} - {self.created_at.date()}"

class Prescription(models.Model):
    medical_record = models.ForeignKey(MedicalRecord, on_delete=models.CASCADE, related_name='prescriptions')
    medication_name = models.CharField(max_length=200)
    dosage = models.CharField(max_length=100)
    frequency = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    instructions = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.medication_name} for {self.medical_record.pet.name}"

class Vaccination(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='vaccinations')
    vaccine_name = models.CharField(max_length=200)
    vaccination_date = models.DateField()
    next_due_date = models.DateField()
    veterinarian = models.ForeignKey(VeterinaryDoctor, on_delete=models.CASCADE)
    notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.vaccine_name} for {self.pet.name} on {self.vaccination_date}"

class ConsultationChat(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Chat for appointment {self.appointment.id}"

class ChatMessage(models.Model):
    chat = models.ForeignKey(ConsultationChat, on_delete=models.CASCADE, related_name='messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.sender.username}: {self.message[:50]}..."
