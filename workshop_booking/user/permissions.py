"""
Кастомные permissions для разграничения прав доступа по ролям.
"""
from rest_framework.permissions import BasePermission
from typing import Literal


class IsAdminRole(BasePermission):
    """
    Разрешение: доступ только пользователям с ролью 'admin'.
    """

    message = "Доступ разрешён только администраторам."

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_admin_role
        )


class IsOwnerOrAdmin(BasePermission):
    """
    Разрешение на уровне объекта: доступ есть у владельца или администратора.
    """

    message = "Вы не являетесь владельцем этого объекта."

    def has_object_permission(self, request, view, obj):
        # Администратор имеет доступ ко всем объектам
        if request.user.is_admin_role:
            return True
        # Обычный пользователь — только к своим объектам
        return obj.user == request.user
    