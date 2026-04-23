from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import stripe
import json
from decimal import Decimal

from .models import Payment, Refund
from store.models import Order, Cart
from pharmacy.models import PrescriptionOrder
from veterinary.models import Appointment

# Configure Stripe (use environment variables in production)
stripe.api_key = 'sk_test_51234567890abcdef'  # Replace with actual test key

@login_required
def create_payment_intent(request):
    """Create a Stripe payment intent for order or prescription"""
    if request.method == 'POST':
        data = json.loads(request.body)
        payment_type = data.get('payment_type')
        amount = data.get('amount')
        
        try:
            # Convert amount to cents for Stripe
            amount_cents = int(float(amount) * 100)
            
            # Create payment intent
            intent = stripe.PaymentIntent.create(
                amount=amount_cents,
                currency='usd',
                metadata={
                    'user_id': request.user.id,
                    'payment_type': payment_type,
                }
            )
            
            # Create payment record
            payment = Payment.objects.create(
                user=request.user,
                payment_type=payment_type,
                amount=Decimal(amount),
                stripe_payment_intent_id=intent.id,
                stripe_client_secret=intent.client_secret,
                status='pending'
            )
            
            return JsonResponse({
                'clientSecret': intent.client_secret,
                'payment_id': payment.id
            })
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

@login_required
def payment_success(request):
    """Handle successful payment"""
    payment_intent_id = request.GET.get('payment_intent')
    payment_type = request.GET.get('type')
    
    try:
        # Retrieve payment intent from Stripe
        intent = stripe.PaymentIntent.retrieve(payment_intent_id)
        
        if intent.status == 'succeeded':
            # Update payment record
            payment = Payment.objects.get(stripe_payment_intent_id=payment_intent_id)
            payment.status = 'completed'
            payment.save()
            
            # Process based on payment type
            if payment_type == 'order':
                # Update order status
                if payment.order:
                    payment.order.payment_status = True
                    payment.order.status = 'confirmed'
                    payment.order.save()
                    messages.success(request, 'Order payment successful! Your order is confirmed.')
                    return redirect('store:order_detail', pk=payment.order.pk)
                    
            elif payment_type == 'consultation':
                # Update appointment payment
                if hasattr(payment, 'appointment'):
                    payment.appointment.payment_status = True
                    payment.appointment.save()
                    messages.success(request, 'Consultation fee paid successfully!')
                    return redirect('veterinary:appointment_detail', pk=payment.appointment.pk)
                    
            elif payment_type == 'prescription':
                # Update prescription order
                if payment.prescription_order:
                    payment.prescription_order.payment_status = True
                    payment.prescription_order.save()
                    messages.success(request, 'Prescription order payment successful!')
                    return redirect('pharmacy:prescription_detail', pk=payment.prescription_order.pk)
            
        else:
            messages.error(request, 'Payment was not successful.')
            
    except Exception as e:
        messages.error(request, f'Payment processing error: {str(e)}')
    
    return redirect('home')

@login_required
def payment_cancelled(request):
    """Handle cancelled payment"""
    messages.info(request, 'Payment was cancelled.')
    return redirect('home')

@require_POST
@csrf_exempt
def stripe_webhook(request):
    """Handle Stripe webhooks"""
    payload = request.body
    sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, 'whsec_1234567890abcdef'  # Replace with actual webhook secret
        )
    except ValueError:
        return JsonResponse({'error': 'Invalid payload'}, status=400)
    except stripe.error.SignatureVerificationError:
        return JsonResponse({'error': 'Invalid signature'}, status=400)
    
    # Handle the event
    if event.type == 'payment_intent.succeeded':
        payment_intent = event.data.object
        # Update payment status
        try:
            payment = Payment.objects.get(stripe_payment_intent_id=payment_intent.id)
            payment.status = 'completed'
            payment.save()
        except Payment.DoesNotExist:
            pass
    
    elif event.type == 'payment_intent.payment_failed':
        payment_intent = event.data.object
        # Update payment status
        try:
            payment = Payment.objects.get(stripe_payment_intent_id=payment_intent.id)
            payment.status = 'failed'
            payment.failure_reason = payment_intent.last_payment_error.message
            payment.save()
        except Payment.DoesNotExist:
            pass
    
    return JsonResponse({'status': 'success'})

@login_required
def refund_request(request, payment_id):
    """Request a refund"""
    payment = get_object_or_404(Payment, id=payment_id, user=request.user)
    
    if request.method == 'POST':
        reason = request.POST.get('reason')
        amount = Decimal(request.POST.get('amount', payment.amount))
        
        if amount <= payment.amount:
            refund = Refund.objects.create(
                payment=payment,
                amount=amount,
                reason=reason
            )
            
            # Process refund with Stripe
            try:
                if payment.stripe_payment_intent_id:
                    stripe_refund = stripe.Refund.create(
                        payment_intent=payment.stripe_payment_intent_id,
                        amount=int(float(amount) * 100)
                    )
                    refund.refund_id = stripe_refund.id
                    refund.status = 'completed'
                    refund.save()
                    
                    messages.success(request, 'Refund processed successfully!')
                else:
                    messages.info(request, 'Refund request submitted for manual processing.')
                    
            except Exception as e:
                messages.error(request, f'Refund processing error: {str(e)}')
        else:
            messages.error(request, 'Refund amount cannot exceed payment amount.')
    
    return redirect('billing:payment_history')

@login_required
def payment_history(request):
    """View payment history"""
    payments = Payment.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'payments': payments,
    }
    return render(request, 'billing/payment_history.html', context)
