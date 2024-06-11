from rest_framework.viewsets import ModelViewSet
from api.Tasks.model import Tasks
from api.Tasks.serializer import TasksSerializer
class TasksViewset(ModelViewSet):
    queryset = Tasks.objects.all()
    serializer_class = TasksSerializer