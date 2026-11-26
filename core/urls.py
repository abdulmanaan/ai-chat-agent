from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Google OAuth routes
    path('auth/', include('social_django.urls', namespace='social')),
    # Chat app routes
    path('', include('chat.urls')),
]
