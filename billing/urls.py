from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('create-payment-intent/', views.create_payment_intent, name='create_payment_intent'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('payment-cancelled/', views.payment_cancelled, name='payment_cancelled'),
    path('stripe-webhook/', views.stripe_webhook, name='stripe_webhook'),
    path('refund/<int:payment_id>/', views.refund_request, name='refund_request'),
    path('payment-history/', views.payment_history, name='payment_history'),
]
