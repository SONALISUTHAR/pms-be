import django_filters
from api.Tasks.model import Tasks

class TasksFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    tags = django_filters.ChoiceFilter(choices=Tasks.TAGS_CHOICES)
    owner = django_filters.CharFilter(lookup_expr='icontains')
    assignee = django_filters.CharFilter(lookup_expr='icontains')
    comment = django_filters.CharFilter(lookup_expr='icontains')
    priority = django_filters.ChoiceFilter(choices=Tasks.PRIORITY_CHOICES)
    due_Date = django_filters.DateFilter()

    class Meta:
        model = Tasks
        fields = ['title', 'description', 'tags', 'owner', 'assignee', 'comment', 'priority', 'due_Date']
