"""
URL-маршруты приложения users.
"""
from django.urls import path

from user.views import (
    CustomTokenObtainPairView,
    MeView,
    RegisterView,
)

urlpatterns = [
    # Регистрация нового пользователя
    path("register/", RegisterView.as_view(), name="user-register"),
    # Вход и получение JWT-токенов
    path("login/", CustomTokenObtainPairView.as_view(), name="user-login"),
    # Профиль текущего пользователя
    path("me/", MeView.as_view(), name="user-me"),
]