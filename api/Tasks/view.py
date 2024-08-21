from rest_framework.viewsets import ModelViewSet
from api.Tasks.model import Task
from api.Tasks.serializer import TasksSerializer

#filter 
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Tasks.filters import TasksFilter
from api.permissions import CustomPermission

class TasksViewset(ModelViewSet):
    queryset = Task.objects.all().order_by("-timestamp")
    serializer_class = TasksSerializer
    permission_classes = [CustomPermission]

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TasksFilter
    search_fields = ['title', 'description', 'comment']
    ordering_fields = ['title', 'priority', 'due_Date']





    # def get_queryset(self):
    #     user = self.request.user
    #     if user.is_superuser:
    #         return Task.objects.all()  # Superuser can access all tasks
    #     elif user.groups.filter(name='TeamLeader').exists():
    #         return Task.objects.filter(team__leader=user.employee)
    #     elif user.groups.filter(name='CompanyUser').exists():
    #         return Task.objects.filter(project__company=user.employee.company)
    #     elif user.groups.filter(name='ProjectManager').exists():
    #         return Task.objects.filter(project__manager=user.employee)
    #     else:
    #         return Task.objects.none()