from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from decimal import Decimal
from .models import Product, Category, Cart, CartItem, Order, OrderItem, Wishlist
from .forms import CartAddProductForm

def home(request):
    featured_products = Product.objects.filter(is_featured=True, is_available=True)[:6]
    categories = Category.objects.all()
    context = {
        'featured_products': featured_products,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)

def product_list(request):
    products = Product.objects.filter(is_available=True)
    categories = Category.objects.all()
    
    category_slug = request.GET.get('category')
    search_query = request.GET.get('search')
    sort_by = request.GET.get('sort', 'name')
    
    if category_slug:
        products = products.filter(category__slug=category_slug)
    
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    if sort_by == 'price_low':
        products = products.order_by('price')
    elif sort_by == 'price_high':
        products = products.order_by('-price')
    elif sort_by == 'newest':
        products = products.order_by('-created_at')
    else:
        products = products.order_by('name')
    
    context = {
        'products': products,
        'categories': categories,
        'current_category': category_slug,
        'search_query': search_query,
        'sort_by': sort_by,
    }
    return render(request, 'store/product_list.html', context)

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk, is_available=True)
    related_products = Product.objects.filter(category=product.category, is_available=True).exclude(pk=pk)[:4]
    
    context = {
        'product': product,
        'related_products': related_products,
        'cart_product_form': CartAddProductForm(),
    }
    return render(request, 'store/product_detail.html', context)

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('product').all()
    
    # Calculate totals
    cart_total = cart.get_total_price()
    shipping_cost = Decimal('10.00') if cart_total > 0 else Decimal('0.00')
    tax_amount = cart_total * Decimal('0.08')  # 8% tax
    final_total = cart_total + shipping_cost + tax_amount
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'cart_total': cart_total,
        'shipping_cost': shipping_cost,
        'tax_amount': tax_amount,
        'final_total': final_total,
    }
    return render(request, 'store/cart_detail.html', context)

@login_required
def cart_add(request, pk):
    product = get_object_or_404(Product, pk=pk, is_available=True)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = CartAddProductForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data['quantity']
            cart_item, created = CartItem.objects.get_or_create(
                cart=cart, product=product,
                defaults={'quantity': quantity}
            )
            if not created:
                cart_item.quantity += quantity
                cart_item.save()
            messages.success(request, f'{product.name} added to cart!')
    else:
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart, product=product,
            defaults={'quantity': 1}
        )
        if not created:
            cart_item.quantity += 1
            cart_item.save()
        messages.success(request, f'{product.name} added to cart!')
    
    return redirect('store:cart_detail')

@login_required
def cart_remove(request, pk):
    cart_item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)
    cart_item.delete()
    messages.success(request, 'Item removed from cart!')
    return redirect('store:cart_detail')

@login_required
def cart_update(request, pk):
    if request.method == 'POST':
        cart_item = get_object_or_404(CartItem, pk=pk, cart__user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            cart_item.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
def cart_clear(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart.items.all().delete()
    messages.success(request, 'Cart cleared!')
    return redirect('store:cart_detail')

@login_required
def wishlist(request):
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    context = {
        'wishlist': wishlist,
    }
    return render(request, 'store/wishlist.html', context)

@login_required
def wishlist_add(request, pk):
    product = get_object_or_404(Product, pk=pk)
    wishlist, created = Wishlist.objects.get_or_create(user=request.user)
    
    if product in wishlist.products.all():
        wishlist.products.remove(product)
        messages.info(request, f'{product.name} removed from wishlist!')
    else:
        wishlist.products.add(product)
        messages.success(request, f'{product.name} added to wishlist!')
    
    return redirect(request.META.get('HTTP_REFERER', 'store:product_list'))

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('product').all()
    
    if not cart_items:
        messages.warning(request, 'Your cart is empty!')
        return redirect('store:cart_detail')
    
    # Calculate totals
    cart_total = cart.get_total_price()
    shipping_cost = Decimal('10.00') if cart_total > 0 else Decimal('0.00')
    tax_amount = cart_total * Decimal('0.08')  # 8% tax
    final_total = cart_total + shipping_cost + tax_amount
    
    context = {
        'cart': cart,
        'cart_items': cart_items,
        'cart_total': cart_total,
        'shipping_cost': shipping_cost,
        'tax_amount': tax_amount,
        'final_total': final_total,
    }
    return render(request, 'store/checkout.html', context)
