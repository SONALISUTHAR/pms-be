import django_filters
from api.Subtasks.model import Subtask

class SubtasksFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    tasks = django_filters.UUIDFilter(field_name='tasks__id')
    status = django_filters.UUIDFilter(field_name='status__id')
    project = django_filters.UUIDFilter(field_name='project__id')

    class Meta:
        model = Subtask
        fields = ['title', 'description', 'tasks', 'status', 'project']
