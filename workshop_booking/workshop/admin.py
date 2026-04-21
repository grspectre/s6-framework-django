"""
Регистрация мастер-класса в панели администратора.
"""
from django.contrib import admin

from workshop.models import Workshop


@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):
    """Отображение мастер-классов в админке."""

    list_display = ("title", "instructor", "date", "location", "max_participants")
    list_filter = ("date", "location")
    search_fields = ("title", "instructor")
    ordering = ("date",)
