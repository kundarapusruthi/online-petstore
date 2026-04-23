from django.urls import path
from . import views

app_name = 'pharmacy'

urlpatterns = [
    path('', views.medicine_list, name='medicine_list'),
    path('categories/', views.medicine_categories, name='medicine_categories'),
    path('medicine/<int:pk>/', views.medicine_detail, name='medicine_detail'),
    path('prescription-order/', views.create_prescription_order, name='create_prescription_order'),
    path('prescription-orders/', views.prescription_orders, name='prescription_orders'),
    path('prescription/<int:pk>/', views.prescription_detail, name='prescription_detail'),
    path('track-delivery/<str:tracking_number>/', views.track_delivery, name='track_delivery'),
]
