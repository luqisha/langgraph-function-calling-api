from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def welcome(request):
    """
    Welcome view for the chat API.
    """
    return JsonResponse({
        "message": "Welcome to the chat API",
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
