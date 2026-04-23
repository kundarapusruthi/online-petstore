from django import forms
from .models import PrescriptionOrder, PrescriptionOrderItem, Medicine, MedicineCategory
from users.models import Pet
from veterinary.models import VeterinaryDoctor, Appointment

class PrescriptionOrderForm(forms.ModelForm):
    class Meta:
        model = PrescriptionOrder
        fields = ['doctor', 'appointment', 'prescription_image', 'additional_notes']
        widgets = {
            'additional_notes': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        
        if user:
            # Filter doctors to only show verified ones
            self.fields['doctor'].queryset = VeterinaryDoctor.objects.filter(verification_status='verified')
            
            # Filter appointments to only show user's appointments
            self.fields['appointment'].queryset = Appointment.objects.filter(
                patient__owner=user
            ).select_related('doctor')

class MedicineSearchForm(forms.Form):
    search = forms.CharField(
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search medicines...'
        })
    )
    category = forms.ModelChoiceField(
        queryset=MedicineCategory.objects.all(),
        required=False,
        empty_label="All Categories",
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    medicine_type = forms.ChoiceField(
        choices=[('', 'All Types')] + Medicine.MEDICINE_TYPES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    prescription_type = forms.ChoiceField(
        choices=[('', 'All Types')] + Medicine.PRESCRIPTION_TYPES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )

class PrescriptionItemForm(forms.ModelForm):
    class Meta:
        model = PrescriptionOrderItem
        fields = ['medicine', 'quantity', 'dosage_instructions']
        widgets = {
            'dosage_instructions': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }
