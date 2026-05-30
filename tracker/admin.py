from django.contrib import admin
from .models import Category, Subscription, Tip

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'color']
    search_fields = ['name']

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'price', 'billing_cycle', 'is_popular']
    list_filter = ['category', 'billing_cycle', 'is_popular']
    search_fields = ['name']

@admin.register(Tip)
class TipAdmin(admin.ModelAdmin):
    list_display = ['title', 'icon', 'order']
