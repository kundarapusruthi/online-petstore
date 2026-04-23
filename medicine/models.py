from django.db import models
from django.contrib.auth import get_user_model
from users.models import Pet
from veterinary.models import VeterinaryDoctor, Appointment

User = get_user_model()

class MedicineCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    
    def __str__(self):
        return self.name

class Medicine(models.Model):
    MEDICINE_TYPES = [
        ('tablet', 'Tablet'),
        ('capsule', 'Capsule'),
        ('liquid', 'Liquid'),
        ('ointment', 'Ointment'),
        ('injection', 'Injection'),
        ('drops', 'Drops'),
        ('spray', 'Spray'),
    ]
    
    PRESCRIPTION_TYPES = [
        ('prescription_required', 'Prescription Required'),
        ('over_the_counter', 'Over the Counter'),
        ('restricted', 'Restricted'),
    ]
    
    name = models.CharField(max_length=200)
    generic_name = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    category = models.ForeignKey(MedicineCategory, on_delete=models.CASCADE)
    medicine_type = models.CharField(max_length=20, choices=MEDICINE_TYPES)
    prescription_type = models.CharField(max_length=30, choices=PRESCRIPTION_TYPES, default='prescription_required')
    manufacturer = models.CharField(max_length=200)
    strength = models.CharField(max_length=100, help_text="e.g., 500mg, 10ml")
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    stock_quantity = models.PositiveIntegerField(default=0)
    min_stock_level = models.PositiveIntegerField(default=10)
    expiry_date = models.DateField()
    storage_conditions = models.TextField(blank=True)
    side_effects = models.TextField(blank=True)
    contraindications = models.TextField(blank=True)
    dosage_instructions = models.TextField(blank=True)
    image = models.ImageField(upload_to='medicine_images/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.strength})"
    
    def is_low_stock(self):
        return self.stock_quantity <= self.min_stock_level
    
    def is_expired(self):
        from django.utils import timezone
        return self.expiry_date < timezone.now().date()

class PrescriptionOrder(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('verified', 'Verified'),
        ('processing', 'Processing'),
        ('ready', 'Ready for Pickup'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor = models.ForeignKey(VeterinaryDoctor, on_delete=models.CASCADE)
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE, blank=True, null=True)
    prescription_image = models.ImageField(upload_to='prescriptions/')
    additional_notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    payment_status = models.BooleanField(default=False)
    verified_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='verified_prescriptions')
    verified_date = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Prescription Order #{self.id} - {self.user.username}"
    
    def calculate_total(self):
        total = sum(item.medicine.unit_price * item.quantity for item in self.items.all())
        self.total_amount = total
        self.save()

class PrescriptionOrderItem(models.Model):
    prescription_order = models.ForeignKey(PrescriptionOrder, on_delete=models.CASCADE, related_name='items')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    dosage_instructions = models.TextField(blank=True)
    price_per_unit = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"{self.quantity} x {self.medicine.name}"
    
    def get_total_price(self):
        return self.quantity * self.price_per_unit
    
    def save(self, *args, **kwargs):
        if not self.price_per_unit:
            self.price_per_unit = self.medicine.unit_price
        super().save(*args, **kwargs)

class DeliveryTracking(models.Model):
    STATUS_CHOICES = [
        ('order_placed', 'Order Placed'),
        ('processing', 'Processing'),
        ('packed', 'Packed'),
        ('shipped', 'Shipped'),
        ('out_for_delivery', 'Out for Delivery'),
        ('delivered', 'Delivered'),
        ('returned', 'Returned'),
    ]
    
    order = models.OneToOneField(PrescriptionOrder, on_delete=models.CASCADE)
    tracking_number = models.CharField(max_length=100, unique=True)
    current_status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='order_placed')
    estimated_delivery = models.DateField(null=True, blank=True)
    delivery_address = models.TextField()
    delivery_instructions = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Tracking #{self.tracking_number} for Order #{self.order.id}"

class DeliveryUpdate(models.Model):
    tracking = models.ForeignKey(DeliveryTracking, on_delete=models.CASCADE, related_name='updates')
    status = models.CharField(max_length=30, choices=DeliveryTracking.STATUS_CHOICES)
    location = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.get_status_display()} - {self.timestamp}"

class MedicineRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('ordered', 'Ordered'),
        ('received', 'Received'),
    ]
    
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    requested_quantity = models.PositiveIntegerField()
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    approved_quantity = models.PositiveIntegerField(null=True, blank=True)
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_requests')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Request for {self.medicine.name} - {self.requested_quantity}"
