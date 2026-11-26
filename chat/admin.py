from django.contrib import admin
from .models import Conversation, Message, DailyMessageCount, WhatsAppSettings, EcommerceSettings


@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['user', 'title', 'created_at', 'updated_at']
    list_filter = ['created_at']
    search_fields = ['user__email', 'title']


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['conversation', 'sender', 'created_at']
    list_filter = ['sender', 'created_at']
    search_fields = ['content']


@admin.register(DailyMessageCount)
class DailyMessageCountAdmin(admin.ModelAdmin):
    list_display = ['user', 'date', 'count']
    list_filter = ['date']
    search_fields = ['user__email']


@admin.register(WhatsAppSettings)
class WhatsAppSettingsAdmin(admin.ModelAdmin):
    list_display = ['user', 'phone_number', 'updated_at']
    search_fields = ['user__email']


@admin.register(EcommerceSettings)
class EcommerceSettingsAdmin(admin.ModelAdmin):
    list_display = ['user', 'store_type', 'store_url', 'updated_at']
    search_fields = ['user__email']
