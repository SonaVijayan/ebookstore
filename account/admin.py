from django.contrib import admin
from .models import Products,Orders

# Register your models here.
admin.site.register(Products)
admin.site.register(Orders)



from django.contrib import admin
from .models import Products

class ProductsAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'price', 'category', 'stock')  # Add stock field to the list display
    list_editable = ('stock',)  # Make stock field editable in the list view
    search_fields = ('title', 'author', 'category')  # Optional: Add search functionality for convenience
    list_filter = ('category',)  # Optional: Add filtering by category

# Unregister the previously registered Products model
admin.site.unregister(Products)  # Unregister the Products model if it was already registered

# Register the Products model with the custom admin configuration
admin.site.register(Products, ProductsAdmin)