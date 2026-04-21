"""
URL-маршруты приложения workshops.
"""
from django.urls import path
from workshop.views import WorkshopDetailView, WorkshopListCreateView

urlpatterns = [
    # Список и создание мастер-классов
    path("", WorkshopListCreateView.as_view(), name="workshop-list-create"),
    # Детали, обновление, удаление мастер-класса по ID
    path("<int:pk>/", WorkshopDetailView.as_view(), name="workshop-detail"),
]