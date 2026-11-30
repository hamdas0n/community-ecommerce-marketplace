from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['category', 'product_name', 'description', 'price', 'stock_quantity', 'image']

# We override the initialization method to safely inject the multiple selection attribute
class MultipleImageForm(ProductForm):
    gallery_images = forms.FileField(
        required=False,
        label="Upload Additional Gallery Images"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Dynamically apply the multiple files select hook safely for the browser
        self.fields['gallery_images'].widget.attrs.update({'multiple': True})
