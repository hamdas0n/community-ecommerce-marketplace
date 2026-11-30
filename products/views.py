from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Product, Category, ProductImage
from .forms import MultipleImageForm

# 1. Customer View: "Browse Products" + "Enter Search Keyword"
def product_list_view(request):
    products = Product.objects.all().order_by('-created_at')
    categories = Category.objects.all()
    
    # Intercept category filter dropdown parameters
    category_id = request.GET.get('category_filter')
    if category_id:
        products = products.filter(category_id=category_id)
    
    # Grab keyword search parameters
    search_query = request.GET.get('search')
    if search_query:
        products = products.filter(product_name__icontains=search_query)
        
    context = {
        'products': products,
        'categories': categories,
    }
    return render(request, 'products/product_list.html', context)

# 2. Customer View: "Select a Product" + "View Product Details"
def product_detail_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'products/product_detail.html', {'product': product})

# 3. Vendor Inventory Dashboard
@login_required
def vendor_product_list(request):
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
    
    my_products = Product.objects.filter(vendor=request.user).order_by('-created_at')
    return render(request, 'products/vendor_product_list.html', {'products': my_products})

# 4. Vendor Action: Add / Create a Product with Multiple Images Loop
@login_required
def product_create(request):
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
        
    if request.method == 'POST':
        form = MultipleImageForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.vendor = request.user
            product.save()
            
            # Catch multiple files from the 'gallery_images' file selection array
            images = request.FILES.getlist('gallery_images')
            for img in images:
                ProductImage.objects.create(product=product, image=img)
                
            messages.success(request, f"Successfully uploaded '{product.product_name}' with gallery assets!")
            return redirect('vendor_product_list')
    else:
        form = MultipleImageForm()
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Upload New Product'})

# 5. Vendor Action: Edit / Update a Product File
@login_required
def product_update(request, product_id):
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
        
    product = get_object_or_404(Product, id=product_id, vendor=request.user)
    
    if request.method == 'POST':
        form = MultipleImageForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            
            # Optionally support appending even more gallery images during edit
            images = request.FILES.getlist('gallery_images')
            for img in images:
                ProductImage.objects.create(product=product, image=img)
                
            messages.success(request, f"Updated '{product.product_name}' details successfully!")
            return redirect('vendor_product_list')
    else:
        form = MultipleImageForm(instance=product)
    return render(request, 'products/product_form.html', {'form': form, 'title': 'Edit Product Details'})

# 6. Vendor Action: Delete a Product
@login_required
def product_delete(request, product_id):
    if request.user.role != 'vendor':
        return redirect('dashboard_redirect')
        
    product = get_object_or_404(Product, id=product_id, vendor=request.user)
    
    if request.method == 'POST':
        product.delete()
        messages.success(request, f"Deleted product entry from server.")
        return redirect('vendor_product_list')
    return render(request, 'products/product_confirm_delete.html', {'product': product})

# 7. Admin Action: Toggle Verification Badge Approval Stamp
@login_required
def admin_approve_product(request, product_id):
    if request.user.role != 'admin' and not request.user.is_superuser:
        return redirect('dashboard_redirect')
    
    product = get_object_or_404(Product, id=product_id)
    product.is_approved = True
    product.save()
    
    messages.success(request, f"Product '{product.product_name}' has been successfully verified!")
    return redirect('admin_dashboard')
