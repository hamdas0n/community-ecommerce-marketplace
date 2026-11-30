from django.urls import path
from . import views

urlpatterns = [
    # Customer Catalog Routes
    path('', views.product_list_view, name='product_list'),
    path('product/<int:product_id>/', views.product_detail_view, name='product_detail'),
    
    # Vendor Management Routes
    path('vendor/my-inventory/', views.vendor_product_list, name='vendor_product_list'),
    path('vendor/product/new/', views.product_create, name='product_create'),
    path('vendor/product/<int:product_id>/edit/', views.product_update, name='product_update'),
    path('vendor/product/<int:product_id>/delete/', views.product_delete, name='product_delete'),
    path('admin/approve-product/<int:product_id>/', views.admin_approve_product, name='admin_approve_product'),

]
