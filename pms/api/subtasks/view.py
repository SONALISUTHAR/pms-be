from rest_framework.viewsets import ModelViewSet
from api.Subtasks.model import Subtasks
from api.Subtasks.serializer import SubtasksSerializer
class SubtasksViewset(ModelViewSet):
    queryset = Subtasks.objects.all()
    serializer_class = SubtasksSerializer