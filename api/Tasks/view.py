from rest_framework.viewsets import ModelViewSet
from api.Tasks.model import Tasks
from api.Tasks.serializer import TasksSerializer

#filter 
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Tasks.filters import TasksFilter

class TasksViewset(ModelViewSet):
    queryset = Tasks.objects.all().order_by("-timestamp")
    serializer_class = TasksSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = TasksFilter
    search_fields = ['title', 'description', 'owner', 'assignee', 'comment']
    ordering_fields = ['title', 'owner', 'assignee', 'priority', 'due_Date']