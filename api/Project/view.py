from rest_framework.viewsets import ModelViewSet
from api.Project.model import Project
from api.Project.serializer import ProjectSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Project.filters import ProjectFilter

class ProjectViewset(ModelViewSet):
    queryset = Project.objects.all().order_by("-timestamp")
    serializer_class = ProjectSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ProjectFilter
    search_fields = ['title', 'description', 'owner_name']
    ordering_fields = ['title', 'status', 'priority', 'due_Date']