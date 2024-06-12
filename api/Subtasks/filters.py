import django_filters
from api.Subtasks.model import Subtasks

class SubtasksFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    status = django_filters.ChoiceFilter(choices=Subtasks.TYPE_CHOICES)
    owner = django_filters.CharFilter(lookup_expr='icontains')
    assignee = django_filters.CharFilter(lookup_expr='icontains')
    comment = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Subtasks
        fields = ['title', 'description', 'status', 'owner', 'assignee', 'comment']
