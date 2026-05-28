from django.contrib import admin

from cart.models import Order, Item

# Register your models here.
admin.site.register(Order)
admin.site.register(Item)