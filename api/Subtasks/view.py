from rest_framework.viewsets import ModelViewSet
from api.Subtasks.model import Subtask
from api.Subtasks.serializer import SubtasksSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Subtasks.filters import SubtasksFilter
from api.permissions import CustomPermission

class SubtasksViewset(ModelViewSet):
    queryset = Subtask.objects.all().order_by("-timestamp")
    serializer_class = SubtasksSerializer
    permission_classes = [CustomPermission]

    # def get_queryset(self):
    #     queryset = super().get_queryset()
    #     task_id = self.request.query_params.get('tasks')
    #     if task_id:
    #         queryset = queryset.filter(task_id=task_id)
    #     return queryset

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = SubtasksFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title']