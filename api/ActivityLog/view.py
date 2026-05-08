from rest_framework.viewsets import ReadOnlyModelViewSet
from api.ActivityLog.model import ActivityLog
from api.ActivityLog.serializer import ActivityLogSerializer
from api.permissions import CustomPermission
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters


class ActivityLogViewset(ReadOnlyModelViewSet):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [CustomPermission]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['model_name', 'object_id', 'action', 'user']
    search_fields = ['object_repr', 'model_name']
    ordering_fields = ['timestamp']
