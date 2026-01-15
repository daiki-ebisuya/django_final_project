from django.contrib import admin
from .models import Product, Basket, BasketItem
from django.contrib.auth.models import User

# Register your models here.


class ProductAdmin(admin.ModelAdmin):
    list_display = ("id","name","price")#('name', 'price') is a tuple containing the fields to be displayed in the admin list view.

admin.site.register(Product, ProductAdmin)


class BasketViewAdmin(admin.ModelAdmin):
    list_display = ("id","user","status","created_at")

admin.site.register(Basket, BasketViewAdmin)

class BasketItemAdmin(admin.ModelAdmin):
    
    list_display = ("id","basket","product","quantity")

admin.site.register(BasketItem, BasketItemAdmin)

