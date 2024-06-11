from rest_framework.viewsets import ModelViewSet
from api.Subtasks.model import Subtasks
from api.Subtasks.serializer import SubtasksSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Subtasks.filters import SubtasksFilter

class SubtasksViewset(ModelViewSet):
    queryset = Subtasks.objects.all().order_by("-timestamp")
    serializer_class = SubtasksSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = SubtasksFilter
    search_fields = ['title', 'description', 'owner', 'assignee', 'comment']
    ordering_fields = ['title', 'status', 'owner', 'assignee']