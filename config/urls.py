from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from datetime import datetime


def welcome(request):
    """
    Welcome view for the chat API - shows API status and available endpoints.
    """
    return JsonResponse({
        "message": "🚀API is working!🚀",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0",
        "endpoints": {
            "admin": "/admin/",
            "chat": "/api/chat/",
        }
    })


urlpatterns = [
    path('', welcome, name='welcome'),
    path('admin/', admin.site.urls),
    path('api/', include('chat.urls')),
]
