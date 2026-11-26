from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_page, name='login'),

    # Chat
    path('chat/', views.chat, name='chat'),
    path('chat/send/', views.send_message, name='send_message'),

    # Settings
    path('settings/whatsapp/', views.whatsapp_settings, name='whatsapp_settings'),
    path('settings/ecommerce/', views.ecommerce_settings, name='ecommerce_settings'),

    # Profile
    path('profile/', views.profile, name='profile'),

    # Admin
    path('admin-panel/reports/', views.admin_reports, name='admin_reports'),
    path('admin-panel/users/', views.admin_users, name='admin_users'),

    # Auth
    path('logout/', views.logout_view, name='logout'),
]
