from django.contrib import admin
from . models import Product

# Easiest way to register the model into the admin page
# admin.site.register(Product)

# Another way of registering model - more control
# Enables configuration and use pre-populated field(s) ->
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ("status", "condition", "creator")
    date_hierarchy = "created"