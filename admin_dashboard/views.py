from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Count, Sum, Avg
from django.utils import timezone
from datetime import datetime, timedelta
from django.http import JsonResponse, HttpResponse
from django.template.loader import render_to_string
import csv
import json

from users.models import User, Pet
from store.models import Product, Order, CartItem
from veterinary.models import Appointment, VeterinaryDoctor
from .models import SystemReport, SystemSettings, Notification, ActivityLog, ContactMessage, FAQ, Testimonial

@staff_member_required
def dashboard(request):
    # Get statistics
    total_users = User.objects.filter(is_customer=True).count()
    total_doctors = VeterinaryDoctor.objects.count()
    total_products = Product.objects.count()
    total_orders = Order.objects.count()
    total_appointments = Appointment.objects.count()
    
    # Recent activities
    recent_orders = Order.objects.order_by('-created_at')[:5]
    recent_appointments = Appointment.objects.order_by('-created_at')[:5]
    recent_users = User.objects.order_by('-date_joined')[:5]
    
    # Revenue statistics (last 30 days)
    thirty_days_ago = timezone.now() - timedelta(days=30)
    recent_orders = Order.objects.filter(created_at__gte=thirty_days_ago)
    total_revenue = recent_orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Top selling products
    top_products = Product.objects.annotate(
        order_count=Count('orderitem')
    ).order_by('-order_count')[:5]
    
    context = {
        'total_users': total_users,
        'total_doctors': total_doctors,
        'total_products': total_products,
        'total_orders': total_orders,
        'total_appointments': total_appointments,
        'total_revenue': total_revenue,
        'recent_orders': recent_orders[:5],
        'recent_appointments': recent_appointments[:5],
        'recent_users': recent_users,
        'top_products': top_products,
    }
    return render(request, 'admin_dashboard/dashboard.html', context)

@staff_member_required
def reports(request):
    report_type = request.GET.get('type', 'sales')
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    if not start_date:
        start_date = (timezone.now() - timedelta(days=30)).date()
    else:
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
    
    if not end_date:
        end_date = timezone.now().date()
    else:
        end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
    
    report_data = {}
    
    if report_type == 'sales':
        orders = Order.objects.filter(
            created_at__date__gte=start_date,
            created_at__date__lte=end_date
        )
        report_data = {
            'total_orders': orders.count(),
            'total_revenue': orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0,
            'average_order_value': orders.aggregate(Avg('total_amount'))['total_amount__avg'] or 0,
            'orders_by_status': orders.values('status').annotate(count=Count('id')),
        }
    
    elif report_type == 'appointments':
        appointments = Appointment.objects.filter(
            created_at__date__gte=start_date,
            created_at__date__lte=end_date
        )
        report_data = {
            'total_appointments': appointments.count(),
            'completed_appointments': appointments.filter(status='completed').count(),
            'cancelled_appointments': appointments.filter(status='cancelled').count(),
            'total_consultation_revenue': appointments.aggregate(Sum('consultation_fee'))['consultation_fee__sum'] or 0,
        }
    
    elif report_type == 'users':
        users = User.objects.filter(
            date_joined__date__gte=start_date,
            date_joined__date__lte=end_date
        )
        report_data = {
            'new_users': users.count(),
            'customers': users.filter(is_customer=True).count(),
            'doctors': users.filter(is_veterinary_doctor=True).count(),
        }
    
    elif report_type == 'products':
        report_data = {
            'total_products': Product.objects.count(),
            'available_products': Product.objects.filter(is_available=True).count(),
            'out_of_stock': Product.objects.filter(stock_quantity=0).count(),
            'low_stock': Product.objects.filter(stock_quantity__lt=10).count(),
        }
    
    # Generate report
    if request.GET.get('generate') == '1':
        report = SystemReport.objects.create(
            report_type=report_type,
            title=f"{report_type.title()} Report ({start_date} to {end_date})",
            start_date=start_date,
            end_date=end_date,
            data=report_data
        )
        messages.success(request, f'Report generated successfully!')
    
    context = {
        'report_type': report_type,
        'start_date': start_date,
        'end_date': end_date,
        'report_data': report_data,
    }
    return render(request, 'admin_dashboard/reports.html', context)

@staff_member_required
def manage_users(request):
    users = User.objects.all().order_by('-date_joined')
    
    # Filters
    user_type = request.GET.get('type')
    if user_type == 'customers':
        users = users.filter(is_customer=True)
    elif user_type == 'doctors':
        users = users.filter(is_veterinary_doctor=True)
    elif user_type == 'staff':
        users = users.filter(is_staff=True)
    
    search = request.GET.get('search')
    if search:
        users = users.filter(
            username__icontains=search
        ) | users.filter(
            email__icontains=search
        ) | users.filter(
            first_name__icontains=search
        ) | users.filter(
            last_name__icontains=search
        )
    
    context = {
        'users': users,
    }
    return render(request, 'admin_dashboard/manage_users.html', context)

@staff_member_required
def manage_products(request):
    products = Product.objects.all().order_by('-created_at')
    
    # Filters
    category = request.GET.get('category')
    if category:
        products = products.filter(category__name=category)
    
    availability = request.GET.get('availability')
    if availability == 'available':
        products = products.filter(is_available=True)
    elif availability == 'unavailable':
        products = products.filter(is_available=False)
    
    stock_status = request.GET.get('stock')
    if stock_status == 'out':
        products = products.filter(stock_quantity=0)
    elif stock_status == 'low':
        products = products.filter(stock_quantity__lt=10)
    
    context = {
        'products': products,
        'categories': Product.objects.values_list('category__name', flat=True).distinct(),
    }
    return render(request, 'admin_dashboard/manage_products.html', context)

@staff_member_required
def manage_appointments(request):
    appointments = Appointment.objects.all().order_by('-appointment_date')
    
    # Filters
    status = request.GET.get('status')
    if status:
        appointments = appointments.filter(status=status)
    
    doctor = request.GET.get('doctor')
    if doctor:
        appointments = appointments.filter(doctor__user__username__icontains=doctor)
    
    date_filter = request.GET.get('date')
    if date_filter == 'today':
        appointments = appointments.filter(appointment_date__date=timezone.now().date())
    elif date_filter == 'week':
        week_start = timezone.now().date() - timedelta(days=timezone.now().weekday())
        appointments = appointments.filter(appointment_date__date__gte=week_start)
    
    context = {
        'appointments': appointments,
        'doctors': VeterinaryDoctor.objects.all(),
    }
    return render(request, 'admin_dashboard/manage_appointments.html', context)

@staff_member_required
def system_settings(request):
    if request.method == 'POST':
        for key, value in request.POST.items():
            if key.startswith('setting_'):
                setting_key = key[8:]  # Remove 'setting_' prefix
                setting, created = SystemSettings.objects.get_or_create(
                    key=setting_key,
                    defaults={'value': value}
                )
                if not created:
                    setting.value = value
                    setting.save()
        
        messages.success(request, 'Settings updated successfully!')
        return redirect('admin_dashboard:system_settings')
    
    settings = SystemSettings.objects.filter(is_active=True)
    context = {
        'settings': settings,
    }
    return render(request, 'admin_dashboard/system_settings.html', context)

@staff_member_required
def notifications(request):
    notifications = Notification.objects.all().order_by('-created_at')
    
    # Create notification
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        notification_type = request.POST.get('type')
        user_id = request.POST.get('user')
        
        if title and message:
            notification = Notification.objects.create(
                title=title,
                message=message,
                notification_type=notification_type
            )
            
            if user_id:
                try:
                    user = User.objects.get(pk=user_id)
                    notification.user = user
                    notification.save()
                except User.DoesNotExist:
                    pass
            
            messages.success(request, 'Notification created successfully!')
            return redirect('admin_dashboard:notifications')
    
    context = {
        'notifications': notifications,
        'users': User.objects.all(),
    }
    return render(request, 'admin_dashboard/notifications.html', context)

@staff_member_required
def export_data(request):
    data_type = request.GET.get('type')
    
    if data_type == 'users':
        users = User.objects.all()
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="users.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Username', 'Email', 'First Name', 'Last Name', 'Date Joined'])
        
        for user in users:
            writer.writerow([user.username, user.email, user.first_name, user.last_name, user.date_joined])
        
        return response
    
    elif data_type == 'orders':
        orders = Order.objects.all()
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="orders.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['Order Number', 'User', 'Total Amount', 'Status', 'Created Date'])
        
        for order in orders:
            writer.writerow([order.order_number, order.user.username, order.total_amount, order.status, order.created_at])
        
        return response
    
    return redirect('admin_dashboard:dashboard')
