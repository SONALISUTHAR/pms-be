from rest_framework.viewsets import ModelViewSet
from api.Project.model import Project
from api.Project.serializer import ProjectSerializer
from django.db.models import Q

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
            user_groups = user.groups.values_list('name', flat=True)

            if 'backoffice' in user_groups:
                # Backoffice users can access all projects within the same company
                return Project.objects.filter(company=employee.company)

            elif 'projectManager' in user_groups:
                # Project Managers can access only the projects where they are the manager
                return Project.objects.filter(manager=employee)

            elif 'teamLeader' in user_groups:
                # Team Leaders can access only the projects related to their teams
                return Project.objects.filter(
                    Q(team_project_FK__leader=employee) | Q(team_project_FK__employees=employee)
                ).distinct()

            else:
                # Regular employees can access only the projects where they are part of the team
                return Project.objects.filter(team_project_FK__employees=employee).distinct()

        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Project.objects.none()
