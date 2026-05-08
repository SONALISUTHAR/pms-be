from rest_framework.viewsets import ModelViewSet
from api.Tasks.model import Task
from api.Tasks.serializer import TasksSerializer
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Tasks.filters import TasksFilter
from api.permissions import CustomPermission
from api.ActivityLog.utils import log_activity
from api.Employee.model import Employee

class TasksViewset(ModelViewSet):
    queryset = Task.objects.all().order_by("-timestamp")
    serializer_class = TasksSerializer
    permission_classes = [CustomPermission]

    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TasksFilter
    search_fields = ['title', 'description', 'comment']
    ordering_fields = ['title', 'priority', 'due_Date']

    def get_queryset(self):
        user = self.request.user
        # employee group — only see tasks assigned to them
        if not user.is_superuser and user.groups.filter(name='employee').exists():
            try:
                employee = Employee.objects.get(user=user)
                return Task.objects.filter(assignee=employee).order_by('-timestamp')
            except Employee.DoesNotExist:
                return Task.objects.none()
        return Task.objects.all().order_by('-timestamp')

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
