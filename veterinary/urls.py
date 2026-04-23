from django.urls import path
from . import views

app_name = 'veterinary'

urlpatterns = [
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/<int:pk>/', views.doctor_detail, name='doctor_detail'),
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('appointments/book/', views.book_appointment, name='book_appointment'),
    path('appointments/<int:pk>/', views.appointment_detail, name='appointment_detail'),
    path('appointments/<int:pk>/cancel/', views.cancel_appointment, name='cancel_appointment'),
    path('appointments/<int:pk>/chat/', views.consultation_chat, name='consultation_chat'),
    path('medical-history/', views.medical_history, name='medical_history'),
    path('vaccination-records/', views.vaccination_records, name='vaccination_records'),
    path('api/available-slots/', views.get_available_slots, name='get_available_slots'),
]
