from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    # Role choices configuration matching your ERD
    ROLE_CHOICES = [
        ('customer', 'Customer'),
        ('vendor', 'Vendor'),
        #admin has been removed from the choices to prevent direct assignment; superusers will be treated as admins by default
    ]
    
    # Custom fields based on your database requirements
    username = models.CharField(max_length=150, unique=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    address = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # These fields are required when creating a superuser via the terminal
    REQUIRED_FIELDS = ['full_name', 'email']

    def __str__(self):
        return f"{self.full_name} ({self.role})"
