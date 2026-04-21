# Workshop Booking System

Система управления бронированием мастер-классов, реализованная на **Django + Django REST Framework**.

## Технологический стек

- Python 3.12
- Django 6.0
- Django REST Framework 3.15
- SimpleJWT — аутентификация по JWT-токенам
- PostgreSQL 16
- Docker + Docker Compose

## Быстрый старт

### 1. Клонируйте репозиторий

git clone <repo-url>
cd workshop_booking

### 2. Создайте файл окружения

cp .env.example .env
# Отредактируйте .env — задайте SECRET_KEY, пароли БД

### 3. Запустите через Docker

docker-compose up --build

### 4. Создайте администратора

docker-compose exec web python manage.py createsuperuser

После создания суперпользователя установите ему роль admin через Django Admin
(http://localhost:8000/admin/) или выполните:

docker-compose exec web python manage.py shell -c "
from src.apps.users.models import User
u = User.objects.get(username='admin')
u.role = 'admin'
u.save()
"

## API Endpoints

| Метод  | URL                        | Описание                         | Доступ            |
|--------|----------------------------|----------------------------------|-------------------|
| POST   | /api/auth/register/        | Регистрация пользователя         | Публичный         |
| POST   | /api/auth/login/           | Вход, получение JWT              | Публичный         |
| POST   | /api/auth/token/refresh/   | Обновление access-токена         | Публичный         |
| GET    | /api/auth/me/              | Профиль текущего пользователя    | Авторизованный    |
| GET    | /api/workshops/            | Список мастер-классов            | Публичный         |
| POST   | /api/workshops/            | Создание мастер-класса           | Admin             |
| GET    | /api/workshops/<id>/       | Детали мастер-класса             | Публичный         |
| PUT    | /api/workshops/<id>/       | Редактирование мастер-класса     | Admin             |
| DELETE | /api/workshops/<id>/       | Удаление мастер-класса           | Admin             |
| GET    | /api/bookings/             | Список своих бронирований        | Авторизованный    |
| POST   | /api/bookings/             | Создание бронирования            | Авторизованный    |
| GET    | /api/bookings/<id>/        | Детали бронирования              | Владелец / Admin  |
| DELETE | /api/bookings/<id>/        | Отмена бронирования              | Владелец / Admin  |

## Тестирование через Postman

1. Импортируйте файл `postman/workshop_booking.postman_collection.json` в Postman.
2. Запустите сервер (`docker-compose up`).
3. Создайте администратора (см. выше).
4. Запустите коллекцию — все запросы выполняются последовательно,
   токены сохраняются автоматически через переменные коллекции.

## Роли пользователей

- **user** — регистрация, просмотр мастер-классов, управление своими бронированиями.
- **admin** — все права user + полный CRUD мастер-классов, просмотр всех бронирований.

## Бизнес-правила

- Нельзя забронировать мастер-класс, который уже прошёл.
- Нельзя забронировать место, если все места заняты.
- Нельзя дважды записаться на один мастер-класс.
- Нельзя создать мастер-класс с датой в прошлом.
