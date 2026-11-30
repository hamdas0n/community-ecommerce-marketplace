from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem

# 1. Customer Tracking Panel View
@login_required
def customer_order_history(request):
    # Fetch all orders placed by the currently logged-in buyer account
    my_orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/customer_order_history.html', {'orders': my_orders})

# 2. Vendor Incoming Orders Manager
@login_required
def vendor_order_manager(request):
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
        
    # Query OrderItems containing items belonging to this specific vendor
    vendor_items = OrderItem.objects.filter(product__vendor=request.user).order_by('-order__created_at')
    
    # Compute total revenue performance metric loops
    total_sales_revenue = sum(item.price * item.quantity for item in vendor_items if item.order.status != 'cancelled')
    
    context = {
        'vendor_items': vendor_items,
        'total_revenue': total_sales_revenue,
    }
    return render(request, 'orders/vendor_order_manager.html', context)

# 3. Action: Vendor Updates Order Lifecycle Fulfillment Status
@login_required
def vendor_update_order_status(request, order_item_id):
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
        
    # Pull the target product line item
    item = get_object_or_404(OrderItem, id=order_item_id, product__vendor=request.user)
    
    if request.method == 'POST':
        new_status = request.POST.get('order_status')
        if new_status in dict(Order.STATUS_CHOICES):
            # Update the parent order ticket configuration tracking status
            order = item.order
            order.status = new_status
            order.save()
            messages.success(request, f"Fulfillment state updated to '{new_status}' successfully.")
            
    return redirect('vendor_order_manager')
