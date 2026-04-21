"""
Регистрация бронирования в панели администратора.
"""
from django.contrib import admin

from booking.models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """Отображение бронирований в админке."""

    list_display = ("user", "workshop", "created_at")
    list_filter = ("workshop", "created_at")
    search_fields = ("user__username", "workshop__title")
    ordering = ("-created_at",)
