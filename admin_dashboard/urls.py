from django.urls import path
from . import views

app_name = 'admin_dashboard'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('reports/', views.reports, name='reports'),
    path('users/', views.manage_users, name='manage_users'),
    path('products/', views.manage_products, name='manage_products'),
    path('appointments/', views.manage_appointments, name='manage_appointments'),
    path('settings/', views.system_settings, name='system_settings'),
    path('notifications/', views.notifications, name='notifications'),
    path('export/', views.export_data, name='export_data'),
]
