"""
Сериализаторы бронирований.
"""
from django.utils import timezone
from rest_framework import serializers

from booking.models import Booking
from workshop.serializers import WorkshopSerializer


class BookingCreateSerializer(serializers.ModelSerializer):
    """
    Сериализатор для создания нового бронирования.
    Содержит всю бизнес-валидацию.
    """

    class Meta:
        model = Booking
        # При создании передаётся только workshop — user берётся из токена
        fields = ("id", "workshop", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_workshop(self, workshop):
        """
        Проверяет:
        - мастер-класс не в прошлом;
        - есть свободные места;
        - пользователь ещё не записан.
        """
        request = self.context.get("request")

        # Проверка: мастер-класс ещё не прошёл
        if workshop.date < timezone.now():
            raise serializers.ValidationError(
                "Нельзя записаться на мастер-класс, который уже прошёл."
            )

        # Проверка: есть свободные места
        if workshop.available_spots <= 0:
            raise serializers.ValidationError(
                "К сожалению, все места на этот мастер-класс уже заняты."
            )

        # Проверка: пользователь ещё не записан на этот мастер-класс
        if Booking.objects.filter(user=request.user, workshop=workshop).exists():
            raise serializers.ValidationError(
                "Вы уже записаны на этот мастер-класс."
            )

        return workshop

    def create(self, validated_data: dict) -> Booking:
        """Создаёт бронирование, автоматически привязывая текущего пользователя."""
        request = self.context.get("request")
        return Booking.objects.create(user=request.user, **validated_data)


class BookingDetailSerializer(serializers.ModelSerializer):
    """
    Сериализатор для отображения бронирования.
    Вложено отображает полную информацию о мастер-классе.
    """

    # Вложенный сериализатор мастер-класса
    workshop = WorkshopSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = ("id", "workshop", "created_at")
        read_only_fields = ("id", "workshop", "created_at")
