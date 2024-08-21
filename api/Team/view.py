from rest_framework.viewsets import ModelViewSet
from api.Team.model import Team
from api.Team.serializer import TeamSerializer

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

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all teams
            return Team.objects.all()

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            # Filter teams by the company associated with the employee's projects
            return Team.objects.filter(project__company=employee.company)
        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Team.objects.none()
