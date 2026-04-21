"""
Корневой файл маршрутизации URL.
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    # Панель администратора Django
    path("admin/", admin.site.urls),

    # Маршруты приложений
    path("api/auth/", include("user.urls")),
    path("api/workshops/", include("workshop.urls")),
    path("api/bookings/", include("booking.urls")),

    # Обновление JWT-токена
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]