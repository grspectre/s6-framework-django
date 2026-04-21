"""
Сериализаторы для регистрации и отображения пользователей.
"""
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from user.models import User


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Сериализатор для регистрации нового пользователя.
    Пароль хешируется перед сохранением.
    """

    # Поле пароля: только запись, с валидацией Django
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
    )

    class Meta:
        model = User
        # Поля, доступные при регистрации
        fields = ("id", "username", "email", "password", "first_name", "last_name")
        extra_kwargs = {
            "email": {"required": True},
        }

    def create(self, validated_data: dict) -> User:
        """Создаёт пользователя с захешированным паролем."""
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", ""),
            role=User.Role.USER,  # Новые пользователи всегда получают роль user
        )
        return user


class UserPublicSerializer(serializers.ModelSerializer):
    """
    Сериализатор для публичного отображения данных пользователя.
    Не содержит пароля и чувствительных полей.
    """

    class Meta:
        model = User
        # Только безопасные поля — без пароля и хешей
        fields = ("id", "username", "email", "first_name", "last_name", "role")
        read_only_fields = ("id", "role")


class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Расширенный сериализатор токена: добавляет роль пользователя в ответ.
    """

    def validate(self, attrs: dict) -> dict:
        data = super().validate(attrs)
        # Добавляем информацию о пользователе к токенам
        data["user"] = {
            "id": self.user.id,
            "username": self.user.username,
            "role": self.user.role,
        }
        return data
    