from django.contrib import admin
from .models import CartItem

@admin.register(CartItem)
class CartAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity')
