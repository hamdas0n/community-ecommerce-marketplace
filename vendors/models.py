from django.db import models
from django.conf import settings

class Vendor(models.Model):
    # Link directly to our Custom User table (specifically filtered for vendor roles)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='vendor_profile',
        limit_choices_to={'role': 'vendor'}
    )
    store_name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    is_approved = models.BooleanField(default=False) # Admin flag to authorize marketplace sellers
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.store_name
