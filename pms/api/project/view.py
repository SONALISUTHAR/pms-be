from rest_framework.viewsets import ModelViewSet
from api.project.model import project
from api.project.serializer import projectSerializer
class projectViewset(ModelViewSet):
    queryset = project.objects.all()
    serializer_class = projectSerializer