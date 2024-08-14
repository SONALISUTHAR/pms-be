from rest_framework.viewsets import ModelViewSet
from api.Project.model import Project
from api.Project.serializer import ProjectSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class ProjectViewset(ModelViewSet):
    queryset = Project.objects.all().order_by("-timestamp")
    serializer_class = ProjectSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = {
        'title': ['exact'],
        'description': ['exact'],
    }
    search_fields = ['title', 'description']






    # def get_queryset(self):
    #     user = self.request.user
    #     if user.is_superuser:
    #         return Project.objects.all()  # Superuser can access all projects
    #     elif user.groups.filter(name='CompanyUser').exists():
    #         return Project.objects.filter(company=user.employee_user_fk.company)
    #     elif user.groups.filter(name='ProjectManager').exists():
    #         return Project.objects.filter(manager=user.employee_user_fk)
    #     else:
    #         return Project.objects.none()