from rest_framework.viewsets import ModelViewSet
from api.Project.model import Project
from api.Project.serializer import ProjectSerializer
class ProjectViewset(ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer