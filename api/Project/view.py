from rest_framework.viewsets import ModelViewSet
from api.Project.model import Project
from api.Project.serializer import ProjectSerializer

# filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Project.filters import ProjectFilter
from api.permissions import CustomPermission
from api.Employee.model import Employee

class ProjectViewset(ModelViewSet):
    queryset = Project.objects.all().order_by("-timestamp")
    serializer_class = ProjectSerializer
    permission_classes = [CustomPermission]

    # filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProjectFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'created_at']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all projects
            return Project.objects.all()

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            # Filter projects by the company associated with the employee
            return Project.objects.filter(company=employee.company)
        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Project.objects.none()
