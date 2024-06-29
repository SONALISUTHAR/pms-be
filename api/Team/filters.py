import django_filters
from api.Team.model import Team

class TeamFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    project = django_filters.NumberFilter(field_name='project__id')
    #employees = django_filters.ModelMultipleChoiceFilter(queryset=Employee.objects.all())

    class Meta:
        model = Team
        fields = ['title', 'description', 'project', 'employees']
