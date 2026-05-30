from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, default='💡', help_text='Emoji icon')
    color = models.CharField(max_length=20, default='#6C63FF', help_text='Hex color')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def __str__(self):
        return self.name


class Subscription(models.Model):
    BILLING_CHOICES = [
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
        ('weekly', 'Weekly'),
    ]

    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    logo_url = models.URLField(blank=True, help_text='URL logo layanan')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='subscriptions')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    billing_cycle = models.CharField(max_length=10, choices=BILLING_CHOICES, default='monthly')
    website_url = models.URLField(blank=True)
    is_popular = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_monthly_price(self):
        if self.billing_cycle == 'yearly':
            return self.price / 12
        elif self.billing_cycle == 'weekly':
            return self.price * 4
        return self.price

    def get_yearly_price(self):
        if self.billing_cycle == 'monthly':
            return self.price * 12
        elif self.billing_cycle == 'weekly':
            return self.price * 52
        return self.price


class Tip(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    icon = models.CharField(max_length=50, default='💡')
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', 'created_at']

    def __str__(self):
        return self.title
