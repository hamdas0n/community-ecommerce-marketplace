from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        # Expose your explicit ERD fields on the registration form
        fields = UserCreationForm.Meta.fields + ('full_name', 'email', 'role', 'phone_number', 'address')
