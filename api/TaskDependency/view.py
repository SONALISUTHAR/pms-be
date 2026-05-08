from rest_framework.viewsets import ModelViewSet
from api.TaskDependency.model import TaskDependency
from api.TaskDependency.serializer import TaskDependencySerializer
from api.permissions import CustomPermission
from django_filters.rest_framework import DjangoFilterBackend


class TaskDependencyViewset(ModelViewSet):
    queryset = TaskDependency.objects.all().order_by('-created_at')
    serializer_class = TaskDependencySerializer
    permission_classes = [CustomPermission]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['task', 'depends_on']
