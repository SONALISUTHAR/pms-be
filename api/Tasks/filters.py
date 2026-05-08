import django_filters
from api.Tasks.model import Task

class TasksFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    tags = django_filters.ChoiceFilter(choices=Task.TAGS_CHOICES)
    comment = django_filters.CharFilter(lookup_expr='icontains')
    priority = django_filters.ChoiceFilter(choices=Task.PRIORITY_CHOICES)
    due_Date = django_filters.DateFilter()
    status = django_filters.UUIDFilter(field_name='status__id')
    project = django_filters.UUIDFilter(field_name='project__id')

    class Meta:
        model = Task
        fields = ['title', 'description', 'tags', 'comment', 'priority', 'due_Date', 'status', 'project']
