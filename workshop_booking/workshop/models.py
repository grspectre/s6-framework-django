"""
Модель мастер-класса (Workshop).
"""
from django.db import models
from django.utils import timezone


class Workshop(models.Model):
    """
    Мастер-класс: содержит название, описание, дату, место и лимит участников.
    """

    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    instructor = models.CharField(max_length=255, verbose_name="Инструктор")
    date = models.DateTimeField(verbose_name="Дата и время проведения")
    location = models.CharField(max_length=255, verbose_name="Место проведения")
    max_participants = models.PositiveIntegerField(
        verbose_name="Максимальное количество участников"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создан")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлён")

    class Meta:
        verbose_name = "Мастер-класс"
        verbose_name_plural = "Мастер-классы"
        ordering = ("date",)

    def __str__(self):
        return f"{self.title} — {self.date.strftime('%d.%m.%Y %H:%M')}"

    @property
    def is_past(self) -> bool:
        """Возвращает True, если мастер-класс уже прошёл."""
        return self.date < timezone.now()

    @property
    def available_spots(self) -> int:
        """Возвращает количество доступных мест."""
        booked = self.bookings.count()
        return max(self.max_participants - booked, 0)
    