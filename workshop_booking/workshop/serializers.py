"""
Сериализаторы мастер-классов.
"""
from rest_framework import serializers
from workshop.models import Workshop


class WorkshopSerializer(serializers.ModelSerializer):
    """
    Сериализатор для отображения и создания мастер-классов.
    Включает вычисляемые поля: доступность мест и статус прошедшего события.
    """

    # Вычисляемые поля только для чтения
    available_spots = serializers.IntegerField(read_only=True)
    is_past = serializers.BooleanField(read_only=True)

    class Meta:
        model = Workshop
        fields = (
            "id",
            "title",
            "description",
            "instructor",
            "date",
            "location",
            "max_participants",
            "available_spots",
            "is_past",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_date(self, value):
        """Запрещает создавать мастер-классы с датой в прошлом."""
        from django.utils import timezone

        if value < timezone.now():
            raise serializers.ValidationError(
                "Нельзя создать мастер-класс с датой в прошлом."
            )
        return value
