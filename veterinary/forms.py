from django import forms
from django.utils import timezone
from .models import Appointment, MedicalRecord, Prescription
from users.models import Pet

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['patient', 'doctor', 'appointment_date', 'consultation_type', 'symptoms', 'notes']
        widgets = {
            'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
            'consultation_type': forms.Select(attrs={'class': 'form-control'}),
            'symptoms': forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Please describe your pet\'s symptoms or reason for visit...'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': 'Any additional information that might be helpful...'}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if user:
            # Filter pets to only show user's pets
            self.fields['patient'].queryset = Pet.objects.filter(owner=user)
            
            # Filter doctors to only show verified ones
            self.fields['doctor'].queryset = self.fields['doctor'].queryset.filter(verification_status='verified')
        
        # Set minimum date to today
        self.fields['appointment_date'].widget.attrs['min'] = timezone.now().strftime('%Y-%m-%dT%H:00')
        
        # Add CSS classes to all fields
        for field_name, field in self.fields.items():
            if field_name not in ['appointment_date', 'consultation_type', 'symptoms', 'notes']:
                field.widget.attrs['class'] = 'form-control'
        
        # Make patient and doctor fields optional for step-by-step process
        self.fields['patient'].required = False
        self.fields['doctor'].required = False
    
    def clean_appointment_date(self):
        appointment_date = self.cleaned_data['appointment_date']
        if appointment_date <= timezone.now():
            raise forms.ValidationError('Appointment date must be in the future.')
        return appointment_date

class MedicalRecordForm(forms.ModelForm):
    class Meta:
        model = MedicalRecord
        fields = ['diagnosis', 'treatment', 'prescription', 'follow_up_date', 'weight', 'temperature', 'heart_rate', 'notes']
        widgets = {
            'diagnosis': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'treatment': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'prescription': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'follow_up_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class PrescriptionForm(forms.ModelForm):
    class Meta:
        model = Prescription
        fields = ['medication_name', 'dosage', 'frequency', 'duration', 'instructions']
        widgets = {
            'instructions': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
