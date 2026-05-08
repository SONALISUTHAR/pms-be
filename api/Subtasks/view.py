from rest_framework.viewsets import ModelViewSet
from api.Subtasks.model import Subtask
from api.Subtasks.serializer import SubtasksSerializer
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Subtasks.filters import SubtasksFilter
from api.permissions import CustomPermission
from api.ActivityLog.utils import log_activity
from api.Employee.model import Employee

class SubtasksViewset(ModelViewSet):
    queryset = Subtask.objects.all().order_by("-timestamp")
    serializer_class = SubtasksSerializer
    permission_classes = [CustomPermission]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = SubtasksFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title']

    def get_queryset(self):
        user = self.request.user
        # employee group — only see subtasks assigned to them
        if not user.is_superuser and user.groups.filter(name='employee').exists():
            try:
                employee = Employee.objects.get(user=user)
                return Subtask.objects.filter(assignee=employee).order_by('-timestamp')
            except Employee.DoesNotExist:
                return Subtask.objects.none()
        return Subtask.objects.all().order_by('-timestamp')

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