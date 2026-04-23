from django.contrib import admin
from .models import VeterinaryDoctor, DoctorAvailability, Appointment, MedicalRecord, Prescription, Vaccination, ConsultationChat, ChatMessage

@admin.register(VeterinaryDoctor)
class VeterinaryDoctorAdmin(admin.ModelAdmin):
    list_display = ('user', 'license_number', 'specialization', 'experience_years', 'consultation_fee', 'is_available')
    list_filter = ('specialization', 'is_available')
    search_fields = ('user__first_name', 'user__last_name', 'license_number', 'specialization')

class DoctorAvailabilityInline(admin.TabularInline):
    model = DoctorAvailability
    extra = 0

class VeterinaryDoctorAdminWithAvailability(VeterinaryDoctorAdmin):
    inlines = [DoctorAvailabilityInline]

@admin.register(DoctorAvailability)
class DoctorAvailabilityAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'day_of_week', 'start_time', 'end_time', 'is_available')
    list_filter = ('day_of_week', 'is_available')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment_date', 'status', 'consultation_fee', 'payment_status')
    list_filter = ('status', 'payment_status', 'appointment_date')
    search_fields = ('patient__name', 'doctor__user__last_name')
    date_hierarchy = 'appointment_date'

@admin.register(MedicalRecord)
class MedicalRecordAdmin(admin.ModelAdmin):
    list_display = ('pet', 'doctor', 'created_at', 'follow_up_date')
    list_filter = ('created_at', 'follow_up_date')
    search_fields = ('pet__name', 'doctor__user__last_name', 'diagnosis')

class PrescriptionInline(admin.TabularInline):
    model = Prescription
    extra = 0

class MedicalRecordAdminWithPrescriptions(MedicalRecordAdmin):
    inlines = [PrescriptionInline]

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('medical_record', 'medication_name', 'dosage', 'frequency', 'duration')
    search_fields = ('medication_name', 'medical_record__pet__name')

@admin.register(Vaccination)
class VaccinationAdmin(admin.ModelAdmin):
    list_display = ('pet', 'vaccine_name', 'vaccination_date', 'next_due_date', 'veterinarian')
    list_filter = ('vaccination_date', 'next_due_date')
    search_fields = ('pet__name', 'vaccine_name', 'veterinarian__user__last_name')

@admin.register(ConsultationChat)
class ConsultationChatAdmin(admin.ModelAdmin):
    list_display = ('appointment', 'created_at')

class ChatMessageInline(admin.TabularInline):
    model = ChatMessage
    extra = 0

class ConsultationChatAdminWithMessages(ConsultationChatAdmin):
    inlines = [ChatMessageInline]

@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ('chat', 'sender', 'message_preview', 'timestamp', 'is_read')
    list_filter = ('is_read', 'timestamp')
    search_fields = ('sender__username', 'message')
    
    def message_preview(self, obj):
        return obj.message[:50] + '...' if len(obj.message) > 50 else obj.message
    message_preview.short_description = 'Message'
