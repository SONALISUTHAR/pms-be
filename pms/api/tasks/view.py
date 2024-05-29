from rest_framework.viewsets import ModelViewSet
from api.tasks.model import tasks
from api.tasks.serializer import tasksSerializer
class tasksViewset(ModelViewSet):
    queryset = tasks.objects.all()
    serializer_class = tasksSerializer