from django.urls import path
from . import views

urlpatterns = [
    path('history/', views.customer_order_history, name='customer_order_history'),
    path('vendor/incoming/', views.vendor_order_manager, name='vendor_order_manager'),
    path('vendor/item/<int:order_item_id>/update/', views.vendor_update_order_status, name='vendor_update_order_status'),
]
