from rest_framework.viewsets import ModelViewSet
from api.Team.model import Team
from api.Team.serializer import TeamSerializer
from django.db.models import Q

# Filters
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Employee.model import Employee
from api.permissions import CustomPermission

class TeamViewset(ModelViewSet):
    queryset = Team.objects.all().order_by("-timestamp")
    serializer_class = TeamSerializer
    permission_classes = [CustomPermission]

    # Filters
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = {
        'title': ['exact'],
        'description': ['exact'],
    }
    search_fields = ['title', 'description']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user, updated_by=self.request.user)

    def perform_update(self, serializer):
        serializer.save(updated_by=self.request.user)

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all teams
            return Team.objects.all()

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            user_groups = user.groups.values_list('name', flat=True)

            if 'backoffice' in user_groups:
                # Backoffice users can access all teams within the same company
                return Team.objects.filter(project__company=employee.company)

            elif 'projectManager' in user_groups:
                # Project Managers can access only the teams related to their projects
                return Team.objects.filter(project__manager=employee)

            elif 'teamLeader' in user_groups:
                # Team Leaders can access only the teams they lead or are part of
                return Team.objects.filter(
                    Q(leader=employee) | Q(employees=employee)
                ).distinct()

            else:
                # Regular employees can access only the teams they are part of
                return Team.objects.filter(employees=employee).distinct()

        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Team.objects.none()

