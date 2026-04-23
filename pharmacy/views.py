from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from .models import Medicine, MedicineCategory, PrescriptionOrder, PrescriptionOrderItem, DeliveryTracking
from users.models import Pet
from veterinary.models import VeterinaryDoctor, Appointment
from .forms import PrescriptionOrderForm, MedicineSearchForm

def medicine_list(request):
    """Browse medicines with search and filtering"""
    medicines = Medicine.objects.filter(is_active=True)
    categories = MedicineCategory.objects.all()
    
    # Search functionality
    search_query = request.GET.get('search')
    if search_query:
        medicines = medicines.filter(
            Q(name__icontains=search_query) |
            Q(generic_name__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Category filter
    category_id = request.GET.get('category')
    if category_id:
        medicines = medicines.filter(category_id=category_id)
    
    # Medicine type filter
    medicine_type = request.GET.get('type')
    if medicine_type:
        medicines = medicines.filter(medicine_type=medicine_type)
    
    # Prescription type filter
    prescription_type = request.GET.get('prescription_type')
    if prescription_type:
        medicines = medicines.filter(prescription_type=prescription_type)
    
    context = {
        'medicines': medicines,
        'categories': categories,
        'search_query': search_query,
        'current_category': category_id,
        'current_type': medicine_type,
        'current_prescription_type': prescription_type,
    }
    return render(request, 'pharmacy/medicine_list.html', context)

def medicine_detail(request, pk):
    """View medicine details"""
    medicine = get_object_or_404(Medicine, pk=pk, is_active=True)
    
    context = {
        'medicine': medicine,
    }
    return render(request, 'pharmacy/medicine_detail.html', context)

def medicine_categories(request):
    """View all medicine categories"""
    categories = MedicineCategory.objects.all()
    
    context = {
        'categories': categories,
    }
    return render(request, 'pharmacy/medicine_categories.html', context)

@login_required
def create_prescription_order(request):
    """Create a new prescription order"""
    if request.method == 'POST':
        form = PrescriptionOrderForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            prescription_order = form.save()
            messages.success(request, 'Prescription order submitted successfully! We will verify it shortly.')
            return redirect('pharmacy:prescription_detail', pk=prescription_order.pk)
    else:
        form = PrescriptionOrderForm(user=request.user)
    
    context = {
        'form': form,
    }
    return render(request, 'pharmacy/create_prescription_order.html', context)

@login_required
def prescription_orders(request):
    """View user's prescription orders"""
    orders = PrescriptionOrder.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'orders': orders,
    }
    return render(request, 'pharmacy/prescription_orders.html', context)

@login_required
def prescription_detail(request, pk):
    """View prescription order details"""
    order = get_object_or_404(PrescriptionOrder, pk=pk, user=request.user)
    
    # Get delivery tracking if available
    tracking = None
    if hasattr(order, 'deliverytracking'):
        tracking = order.deliverytracking
    
    context = {
        'order': order,
        'tracking': tracking,
    }
    return render(request, 'pharmacy/prescription_detail.html', context)

def track_delivery(request, tracking_number):
    """Track delivery status"""
    try:
        tracking = DeliveryTracking.objects.get(tracking_number=tracking_number)
        updates = tracking.updates.all().order_by('-timestamp')
        
        context = {
            'tracking': tracking,
            'updates': updates,
        }
        return render(request, 'pharmacy/track_delivery.html', context)
    except DeliveryTracking.DoesNotExist:
        messages.error(request, 'Invalid tracking number.')
        return redirect('home')

@login_required
def add_to_prescription_cart(request, medicine_id):
    """Add medicine to prescription cart (AJAX)"""
    if request.method == 'POST':
        medicine = get_object_or_404(Medicine, pk=medicine_id, is_active=True)
        quantity = int(request.POST.get('quantity', 1))
        
        # Store in session for prescription cart
        cart = request.session.get('prescription_cart', [])
        
        # Check if medicine already in cart
        for item in cart:
            if item['medicine_id'] == medicine_id:
                item['quantity'] += quantity
                break
        else:
            cart.append({
                'medicine_id': medicine_id,
                'name': medicine.name,
                'strength': medicine.strength,
                'price': float(medicine.unit_price),
                'quantity': quantity
            })
        
        request.session['prescription_cart'] = cart
        request.session.modified = True
        
        return JsonResponse({
            'success': True,
            'message': f'{medicine.name} added to prescription cart',
            'cart_count': len(cart)
        })
    
    return JsonResponse({'success': False, 'message': 'Invalid request'})

@login_required
def prescription_cart(request):
    """View prescription cart"""
    cart = request.session.get('prescription_cart', [])
    
    # Calculate total
    total = sum(item['price'] * item['quantity'] for item in cart)
    
    context = {
        'cart': cart,
        'total': total,
    }
    return render(request, 'pharmacy/prescription_cart.html', context)

@login_required
def clear_prescription_cart(request):
    """Clear prescription cart"""
    request.session['prescription_cart'] = []
    request.session.modified = True
    messages.info(request, 'Prescription cart cleared.')
    return redirect('pharmacy:prescription_cart')
