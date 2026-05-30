from django import forms
from .models import Subscription, Category, Tip


class SubscriptionForm(forms.ModelForm):
    class Meta:
        model = Subscription
        fields = ['name', 'description', 'logo_url', 'category', 'price', 'billing_cycle', 'website_url', 'is_popular']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama layanan'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Deskripsi singkat'}),
            'logo_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'billing_cycle': forms.Select(attrs={'class': 'form-control'}),
            'website_url': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://...'}),
            'is_popular': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'icon', 'color']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nama kategori'}),
            'icon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '🎬'}),
            'color': forms.TextInput(attrs={'class': 'form-control', 'type': 'color'}),
        }


class TipForm(forms.ModelForm):
    class Meta:
        model = Tip
        fields = ['title', 'content', 'icon', 'order']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Judul tips'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'icon': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '💡'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }
