import django_filters
from api.Status.model import Status

class StatusFilter(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains')
    description = django_filters.CharFilter(lookup_expr='icontains')
    roles = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Status
        fields = ['title', 'description', 'roles']
