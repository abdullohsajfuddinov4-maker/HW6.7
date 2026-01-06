from django.urls import path
from .views import (
    ListPhoneAPIView,
    DetailPhoneAPIView,
    UpdatePhoneAPIView,
    DeletePhoneAPIView,
    CreatePhoneAPIView,
    CreateListAPIView,
    DetailDeleteUpdateAPIView,
    CRUDPhoneAPIView,
)

urlpatterns = [
    path('phones/', ListPhoneAPIView.as_view(), name='phone-list'),
    path('phones/create/', CreatePhoneAPIView.as_view(), name='phone-create'),
    path('phones/<int:pk>/', DetailPhoneAPIView.as_view(), name='phone-detail'),
    path('phones/update/<int:pk>/', UpdatePhoneAPIView.as_view(), name='phone-update'),
    path('phones/delete/<int:pk>/', DeletePhoneAPIView.as_view(), name='phone-delete'),
    path('phones/retrieve-update/<int:pk>/', CreateListAPIView.as_view(), name='phone-retrieve-update'),
    path('phones/retrieve-delete/<int:pk>/', DetailDeleteUpdateAPIView.as_view(), name='phone-retrieve-delete'),
    path('phones/crud/<int:pk>/', CRUDPhoneAPIView.as_view(), name='phone-crud'),
]