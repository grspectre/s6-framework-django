"""
Модель бронирования (Booking).
"""
from django.conf import settings
from django.db import models


class Booking(models.Model):
    """
    Бронирование: связывает пользователя с мастер-классом.
    Ограничение unique_together запрещает повторную запись.
    """

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Пользователь",
    )
    workshop = models.ForeignKey(
        "workshop.Workshop",
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="Мастер-класс",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата бронирования")

    class Meta:
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"
        ordering = ("-created_at",)
        # Запрет повторного бронирования одного мастер-класса одним пользователем
        constraints = [
            models.UniqueConstraint(
                fields=("user", "workshop"),
                name="unique_user_workshop_booking",
            )
        ]

    def __str__(self):
        return f"{self.user.username} → {self.workshop.title}"
