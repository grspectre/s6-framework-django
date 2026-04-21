"""
Представления для работы с мастер-классами.
"""
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from user.permissions import IsAdminRole
from workshop.models import Workshop
from workshop.serializers import WorkshopSerializer


class WorkshopListCreateView(APIView):
    """
    GET  /api/workshops/       — публичный список мастер-классов
    POST /api/workshops/       — создание нового мастер-класса (только admin)
    """

    filter_backends = (DjangoFilterBackend, filters.OrderingFilter)

    def get_permissions(self):
        """GET доступен всем, POST — только администраторам."""
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAdminRole()]

    def get(self, request: Request) -> Response:
        """
        Возвращает список всех мастер-классов.
        Использует prefetch_related для избежания N+1 при подсчёте броней.
        """
        workshops = (
            Workshop.objects.prefetch_related("bookings")
            .all()
            .order_by("date")
        )
        serializer = WorkshopSerializer(workshops, many=True)
        return Response(serializer.data)

    def post(self, request: Request) -> Response:
        """Создаёт новый мастер-класс. Доступно только для роли admin."""
        serializer = WorkshopSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class WorkshopDetailView(APIView):
    """
    GET    /api/workshops/<id>/ — публичный просмотр деталей мастер-класса
    PUT    /api/workshops/<id>/ — редактирование (только admin)
    DELETE /api/workshops/<id>/ — удаление (только admin)
    """

    def get_permissions(self):
        """GET доступен всем, остальные методы — только администраторам."""
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAdminRole()]

    def _get_workshop(self, pk: int) -> Workshop | None:
        """Вспомогательный метод: получает мастер-класс по PK или возвращает None."""
        try:
            return Workshop.objects.prefetch_related("bookings").get(pk=pk)
        except Workshop.DoesNotExist:
            return None

    def get(self, request: Request, pk: int) -> Response:
        """Возвращает детальную информацию о мастер-классе."""
        workshop = self._get_workshop(pk)
        if not workshop:
            return Response(
                {"detail": "Мастер-класс не найден."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = WorkshopSerializer(workshop)
        return Response(serializer.data)

    def put(self, request: Request, pk: int) -> Response:
        """Обновляет данные мастер-класса. Доступно только для admin."""
        workshop = self._get_workshop(pk)
        if not workshop:
            return Response(
                {"detail": "Мастер-класс не найден."},
                status=status.HTTP_404_NOT_FOUND,
            )
        serializer = WorkshopSerializer(workshop, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request: Request, pk: int) -> Response:
        """Удаляет мастер-класс. Доступно только для admin."""
        workshop = self._get_workshop(pk)
        if not workshop:
            return Response(
                {"detail": "Мастер-класс не найден."},
                status=status.HTTP_404_NOT_FOUND,
            )
        workshop.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
