"""
Представления для регистрации и получения профиля пользователя.
"""
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView

from user.serializers import (
    CustomTokenObtainPairSerializer,
    UserPublicSerializer,
    UserRegistrationSerializer,
)


class RegisterView(APIView):
    """
    Эндпоинт регистрации нового пользователя.
    Доступен без аутентификации.
    """

    permission_classes = (AllowAny,)

    def post(self, request: Request) -> Response:
        """Создаёт нового пользователя и возвращает его публичные данные."""
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        # Возвращаем публичные данные без пароля
        output_serializer = UserPublicSerializer(user)
        return Response(output_serializer.data, status=status.HTTP_201_CREATED)


class CustomTokenObtainPairView(TokenObtainPairView):
    """
    Эндпоинт входа: возвращает JWT-токены + базовую информацию о пользователе.
    """

    serializer_class = CustomTokenObtainPairSerializer
    permission_classes = (AllowAny,)


class MeView(APIView):
    """
    Эндпоинт для получения профиля текущего авторизованного пользователя.
    """

    permission_classes = (IsAuthenticated,)

    def get(self, request: Request) -> Response:
        """Возвращает публичные данные текущего пользователя."""
        serializer = UserPublicSerializer(request.user)
        return Response(serializer.data)
