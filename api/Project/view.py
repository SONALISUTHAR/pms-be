from rest_framework.viewsets import ModelViewSet
from api.Project.model import Project
from api.Project.serializer import ProjectSerializer

# #filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class ProjectViewset(ModelViewSet):
    queryset = Project.objects.all().order_by("-timestamp")
    serializer_class = ProjectSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = {
        'status': ['exact'],
        'priority': ['exact'],
        'company_name': ['exact'],
        'created_by': ['exact'],
        'updated_by': ['exact'],
    }
    search_fields = ['title', 'description']
