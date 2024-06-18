import django_filters
from api.Project.model import Project

class ProjectFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    status = django_filters.CharFilter(lookup_expr='icontains')
    company = django_filters.CharFilter(field_name='owner_name__name', lookup_expr='icontains')
    priority = django_filters.ChoiceFilter(choices=Project.PRIORITY_CHOICES)
    due_Date = django_filters.DateFilter()

    class Meta:
        model = Project
        fields = ['title', 'description', 'status', 'company', 'priority', 'due_Date']
