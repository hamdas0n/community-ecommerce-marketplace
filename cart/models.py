from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from products.models import Product

class Cart(models.Model):
    # Links the shopping cart session to our custom User model
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart {self.id} - User: {self.user.username}"

class CartItem(models.Model):
    # Links an item to a specific cart bucket session
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    # Pulls inventory product data from our products app
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.product.product_name}"
