from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from products.models import Product
from .models import Cart, CartItem
from orders.models import Order, OrderItem
from payments.models import Payment

# 1. View Active Shopping Cart
@login_required
def view_cart(request):
    # Fetch user's cart or initialize a fresh record row if empty
    cart, created = Cart.objects.get_or_create(user=request.user)
    items = cart.items.all()
    
    # Calculate cart total sum dynamically via simple python math computation
    total_price = sum(item.product.price * item.quantity for item in items)
    
    context = {
        'cart': cart,
        'items': items,
        'total_price': total_price,
    }
    return render(request, 'cart/view_cart.html', context)

# 2. Add an Item to Cart
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    # Check if item exists in cart already to increment count instead of adding duplicates
    cart_item, item_created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()
        
    messages.success(request, f"Added '{product.product_name}' to your cart basket.")
    return redirect('view_cart')

# 3. Modify/Remove Cart Item row
@login_required
def remove_from_cart(request, item_id):
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    messages.info(request, "Removed item entry from cart.")
    return redirect('view_cart')

# 4. Checkout & Place Order Action (The flowchart endpoint)
@login_required
def checkout_view(request):
    cart = get_object_or_404(Cart, user=request.user)
    items = cart.items.all()
    
    if not items:
        messages.warning(request, "Your shopping cart is empty.")
        return redirect('product_list')
        
    if request.method == 'POST':
        shipping_address = request.POST.get('shipping_address')
        payment_method = request.POST.get('payment_method')
        
        if not shipping_address:
            messages.error(request, "Please fill out a valid delivery routing address.")
            return render(request, 'cart/checkout.html', {'items': items, 'total_price': total_price})
            
        total_amount = sum(item.product.price * item.quantity for item in items)
        
        # A. Store core Master Ticket Entry into orders schema table
        order = Order.objects.create(
            user=request.user,
            total_amount=total_amount,
            status='paid' if payment_method == 'card' else 'pending',
            shipping_address=shipping_address
        )
        
        # B. Map nested structural line items to freeze historical point-of-sale pricing
        for item in items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.price,
                quantity=item.quantity
            )
            # Reduce inventory item allocation parameters
            item.product.stock_quantity -= item.quantity
            item.product.save()
            
        # C. Seed financial audit row mapping matching Payment Entity settings
        Payment.objects.create(
            order=order,
            payment_method=payment_method,
            amount_paid=total_amount,
            status='completed' if payment_method == 'card' else 'pending'
        )
        
        # Clear out current shopping cart lines
        items.delete()
        
        messages.success(request, f"Success! Your Order #{order.id} has been submitted safely.")
        return redirect('customer_dashboard')
        
    total_price = sum(item.product.price * item.quantity for item in items)
    return render(request, 'cart/checkout.html', {'items': items, 'total_price': total_price})

# 5. Direct Express Checkout Shortcut bypassing active Cart Basket view tables
@login_required
def direct_checkout_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        shipping_address = request.POST.get('shipping_address')
        payment_method = request.POST.get('payment_method')
        
        if not shipping_address:
            messages.error(request, "Please fill out a valid delivery routing address.")
            return render(request, 'cart/direct_checkout.html', {'product': product, 'total_price': product.price})
            
        # A. Store core Master Ticket Entry into orders schema table
        order = Order.objects.create(
            user=request.user,
            total_amount=product.price,
            status='paid' if payment_method == 'card' else 'pending',
            shipping_address=shipping_address
        )
        
        # B. Map single structural line item to freeze historical point-of-sale pricing
        OrderItem.objects.create(
            order=order,
            product=product,
            price=product.price,
            quantity=1
        )
        
        # Reduce inventory item allocation parameters
        product.stock_quantity -= 1
        product.save()
        
        # C. Seed financial audit row mapping matching Payment Entity settings
        Payment.objects.create(
            order=order,
            payment_method=payment_method,
            amount_paid=product.price,
            status='completed' if payment_method == 'card' else 'pending'
        )
        
        messages.success(request, f"Success! Your Express Order #{order.id} has been submitted safely.")
        return redirect('customer_dashboard')
        
    return render(request, 'cart/direct_checkout.html', {'product': product, 'total_price': product.price})

# 6. Process payment on a previously pending order ticket
@login_required
def pay_pending_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    if order.status == 'pending':
        # Simulate an instant card payment success sweep
        order.status = 'paid'
        order.save()
        
        # Update your matching entry record row inside the payments table
        if hasattr(order, 'payment'):
            order.payment.status = 'completed'
            order.payment.save()
            
        messages.success(request, f"Payment successful for Order #{order.id}!")
    else:
        messages.info(request, "This order is already processed or completed.")
        
    return redirect('customer_order_history')
