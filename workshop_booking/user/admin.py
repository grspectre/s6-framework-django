"""
Регистрация модели пользователя в панели администратора.
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from user.models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Отображение пользователей в админке с полем роли."""

    list_display = ("username", "email", "role", "is_staff", "is_active")
    list_filter = ("role", "is_staff", "is_active")

    # Добавляем поле role в форму редактирования
    fieldsets = [
        *UserAdmin.fieldsets,
        ("Роль в системе", {"fields": ("role",)}),
    ]
