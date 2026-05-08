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
from api.ActivityLog.utils import log_activity

class ProjectViewset(ModelViewSet):
    queryset = Project.objects.all().order_by("-timestamp")
    serializer_class = ProjectSerializer
    permission_classes = [CustomPermission]

    # filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProjectFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'created_at']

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

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            return Project.objects.all()

        try:
            employee = Employee.objects.get(user=user)
            user_groups = user.groups.values_list('name', flat=True)

            if 'backoffice' in user_groups:
                return Project.objects.filter(company=employee.company)
            elif 'projectManager' in user_groups:
                return Project.objects.filter(manager=employee)
            elif 'teamLeader' in user_groups:
                return Project.objects.filter(
                    Q(team_project_FK__leader=employee) | Q(team_project_FK__employees=employee)
                ).distinct()
            else:
                return Project.objects.filter(team_project_FK__employees=employee).distinct()
        except Employee.DoesNotExist:
            return Project.objects.none()
