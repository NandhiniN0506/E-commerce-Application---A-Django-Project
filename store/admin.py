from django.contrib import admin
from .models import Product

class Product_details(admin.ModelAdmin):
    list_display = ("title",)
# Register your models here.
admin.site.register(Product , Product_details)