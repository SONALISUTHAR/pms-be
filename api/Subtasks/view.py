from rest_framework.viewsets import ModelViewSet
from api.Subtasks.model import Subtask
from api.Subtasks.serializer import SubtasksSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Subtasks.filters import SubtasksFilter
from api.permissions import CustomPermission
from api.ActivityLog.utils import log_activity

class SubtasksViewset(ModelViewSet):
    queryset = Subtask.objects.all().order_by("-timestamp")
    serializer_class = SubtasksSerializer
    permission_classes = [CustomPermission]

    # def get_queryset(self):
    #     queryset = super().get_queryset()
    #     task_id = self.request.query_params.get('tasks')
    #     if task_id:
    #         queryset = queryset.filter(task_id=task_id)
    #     return queryset

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = SubtasksFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title']

    def perform_create(self, serializer):
        instance = serializer.save(created_by=self.request.user, updated_by=self.request.user)
        log_activity(self.request.user, 'created', instance)

    def perform_update(self, serializer):
        old = {f: str(getattr(serializer.instance, f)) for f in serializer.validated_data}
        instance = serializer.save(updated_by=self.request.user)
        new = {f: str(getattr(instance, f)) for f in serializer.validated_data}
        log_activity(self.request.user, 'updated', instance, changes={'before': old, 'after': new})

    def perform_destroy(self, instance):
        log_activity(self.request.user, 'deleted', instance)
        instance.delete()