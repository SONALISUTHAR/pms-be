from rest_framework.viewsets import ModelViewSet
from api.subtasks.model import subtasks
from api.subtasks.serializer import subtasksSerializer
class subtasksViewset(ModelViewSet):
    queryset = subtasks.objects.all()
    serializer_class = subtasksSerializer