from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm
from vendors.models import Vendor
from django.shortcuts import get_object_or_404
from products.models import Product


# 1. User Registration View
def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Automatically log in user after signing up
            messages.success(request, f"Account created for {user.full_name}!")
            return redirect('dashboard_redirect')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

# 2. User Login View
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard_redirect')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

# 3. User Logout View
def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')

# 4. Central Traffic Router View (The Core Logic)
@login_required
def dashboard_redirect(request):
    if request.user.is_superuser or request.user.role == 'admin':
        return redirect('admin_dashboard')
    elif request.user.role == 'vendor':
        return redirect('vendor_dashboard')
    else:
        return redirect('customer_dashboard')

# --- Role-Isolated Dashboard Views ---

@login_required
def customer_dashboard(request):
    # Fetch the latest 8 products uploaded to the marketplace
    featured_products = Product.objects.all().order_by('-created_at')[:8]

    context = {
        'featured_products': featured_products,
    }
    return render(request, 'accounts/customer_dashboard.html', context)


@login_required
def vendor_dashboard(request):
    # Ensure standard customers can't manually access this view via URLs
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
    return render(request, 'accounts/vendor_dashboard.html')

@login_required
def admin_dashboard(request):
    if request.user.role != 'admin' and not request.user.is_superuser:
        return redirect('dashboard_redirect')
    
    pending_vendors = Vendor.objects.filter(is_approved=False).order_by('-created_at')
    approved_vendors = Vendor.objects.filter(is_approved=True).order_by('-created_at')

    context = {
        'pending_vendors': pending_vendors,
        'approved_vendors': approved_vendors,
    }
    return render(request, 'accounts/admin_dashboard.html', context)


# 5. Feature: Become a Vendor (Converts Customer Role)
@login_required
def become_vendor(request):
    if request.method == 'POST':
        store_name = request.POST.get('store_name')
        description = request.POST.get('description')
        
        if store_name:
            # Upgrade the user's base role field
            request.user.role = 'vendor'
            request.user.save()
            
            # Instantly seed the corresponding profile table inside your vendors app
            Vendor.objects.create(
                user=request.user,
                store_name=store_name,
                description=description
            )
            messages.success(request, "Congratulations! You are now a vendor.")
            return redirect('dashboard_redirect')
            
    return render(request, 'accounts/become_vendor.html')

@login_required
def approve_vendor(request, vendor_id):
    if request.user.role != 'admin' and not request.user.is_superuser:
        return redirect('dashboard_redirect')
    
    vendor = get_object_or_404(Vendor, id=vendor_id)
    vendor.is_approved = True
    vendor.save()
    
    messages.success(request, f"Store '{vendor.store_name}' has been successfully approved!")
    return redirect('admin_dashboard')
