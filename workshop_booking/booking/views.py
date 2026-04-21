"""
Представления для работы с бронированиями.
"""
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from booking.models import Booking
from booking.serializers import BookingCreateSerializer, BookingDetailSerializer
from user.permissions import IsOwnerOrAdmin


class BookingListCreateView(APIView):
    """
    GET  /api/bookings/ — список своих бронирований (пользователь видит только свои)
    POST /api/bookings/ — создание нового бронирования
    """

    permission_classes = (IsAuthenticated,)

    def get(self, request: Request) -> Response:
        """
        Возвращает бронирования текущего пользователя.
        Использует select_related для оптимизации — избегаем N+1 запросов.
        Администратор видит все бронирования.
        """
        if request.user.is_admin_role:
            # Администратор видит все брони
            bookings = Booking.objects.select_related(
                "user", "workshop"
            ).all()
        else:
            # Обычный пользователь — только свои
            bookings = Booking.objects.select_related(
                "user", "workshop"
            ).filter(user=request.user)

        serializer = BookingDetailSerializer(bookings, many=True)
        return Response(serializer.data)

    def post(self, request: Request) -> Response:
        """Создаёт новое бронирование для текущего авторизованного пользователя."""
        serializer = BookingCreateSerializer(
            data=request.data,
            context={"request": request},
        )
        serializer.is_valid(raise_exception=True)
        booking = serializer.save()
        # Возвращаем детальный вид с вложенными данными мастер-класса
        output_serializer = BookingDetailSerializer(booking)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)


class BookingDetailView(APIView):
    """
    GET    /api/bookings/<id>/ — просмотр конкретного бронирования
    DELETE /api/bookings/<id>/ — отмена бронирования
    """

    permission_classes = (IsAuthenticated, IsOwnerOrAdmin)

    def _get_booking(self, pk: int) -> Booking | None:
        """Вспомогательный метод: получает бронирование с оптимизированным запросом."""
        try:
            return Booking.objects.select_related("user", "workshop").get(pk=pk)
        except Booking.DoesNotExist:
            return None

    def get(self, request: Request, pk: int) -> Response:
        """Возвращает детали конкретного бронирования."""
        booking = self._get_booking(pk)
        if not booking:
            return Response(
                {"detail": "Бронирование не найдено."},
                status=status.HTTP_404_NOT_FOUND,
            )
        # Проверяем права на уровне объекта
        self.check_object_permissions(request, booking)
        serializer = BookingDetailSerializer(booking)
        return Response(serializer.data)

    def delete(self, request: Request, pk: int) -> Response:
        """Отменяет бронирование. Доступно владельцу или администратору."""
        booking = self._get_booking(pk)
        if not booking:
            return Response(
                {"detail": "Бронирование не найдено."},
                status=status.HTTP_404_NOT_FOUND,
            )
        # Проверяем права на уровне объекта
        self.check_object_permissions(request, booking)
        booking.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
