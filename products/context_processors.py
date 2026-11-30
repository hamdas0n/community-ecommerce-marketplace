from .models import Category

def category_list_processor(request):
    # This automatically injects categories into every template globally
    return {
        'global_categories': Category.objects.all().order_by('category_name')
    }
