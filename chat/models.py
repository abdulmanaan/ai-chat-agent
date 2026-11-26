from django.db import models
from django.contrib.auth.models import User


class Conversation(models.Model):
    # One conversation per user session
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conversations')
    title = models.CharField(max_length=255, default='New Conversation')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - {self.title}"

    class Meta:
        ordering = ['-updated_at']


class Message(models.Model):
    SENDER_CHOICES = [
        ('user', 'User'),
        ('ai', 'AI'),
    ]

    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name='messages')
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender}: {self.content[:50]}"

    class Meta:
        ordering = ['created_at']


class DailyMessageCount(models.Model):
    # Tracks how many messages a user has sent today
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='daily_counts')
    date = models.DateField()
    count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.count}"

    class Meta:
        # Each user can only have one record per day
        unique_together = ('user', 'date')


class WhatsAppSettings(models.Model):
    # Stores WhatsApp Business API credentials per user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='whatsapp_settings')
    phone_number = models.CharField(max_length=20, blank=True)
    api_key = models.CharField(max_length=500, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - WhatsApp Settings"


class EcommerceSettings(models.Model):
    STORE_CHOICES = [
        ('shopify', 'Shopify'),
        ('amazon', 'Amazon'),
        ('woocommerce', 'WooCommerce'),
        ('other', 'Other'),
    ]

    # Stores e-commerce integration details per user
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='ecommerce_settings')
    store_type = models.CharField(max_length=50, choices=STORE_CHOICES, blank=True)
    store_url = models.URLField(blank=True)
    api_key = models.CharField(max_length=500, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - E-commerce Settings"
