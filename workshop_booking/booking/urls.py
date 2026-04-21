"""
URL-маршруты приложения bookings.
"""
from django.urls import path

from booking.views import BookingDetailView, BookingListCreateView

urlpatterns = [
    # Список своих бронирований и создание нового
    path("", BookingListCreateView.as_view(), name="booking-list-create"),
    # Просмотр и отмена конкретного бронирования
    path("<int:pk>/", BookingDetailView.as_view(), name="booking-detail"),
]