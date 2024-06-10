import django_filters
from api.Company.model import Company

class CompanyFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    type = django_filters.ChoiceFilter(choices=Company.TYPE_CHOICES)
    active = django_filters.BooleanFilter()

    class Meta:
        model = Company
        fields = ['name', 'type', 'active']
