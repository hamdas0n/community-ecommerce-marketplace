from django.urls import path
from . import views

urlpatterns = [
    path('', views.view_cart, name='view_cart'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('direct-checkout/<int:product_id>/', views.direct_checkout_view, name='direct_checkout'),
    path('order/<int:order_id>/pay/', views.pay_pending_order, name='pay_pending_order'),

]
