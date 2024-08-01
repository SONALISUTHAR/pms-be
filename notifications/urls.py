from django.urls import path
from .views import NotificationListCreateView, NotificationDetailView

urlpatterns = [
    path('notification/', NotificationListCreateView.as_view(), name='notification-list-create'),
    path('notification/<int:pk>/', NotificationDetailView.as_view(), name='notification-detail'),
]
