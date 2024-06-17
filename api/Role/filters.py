import django_filters
from django.contrib.auth.models import Group

class RoleFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    permissions = django_filters.CharFilter(lookup_expr='icontains')
    
    class Meta:
        model = Group
        fields = ['name','permissions']
