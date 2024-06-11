import django_filters
from api.Employee.model import Employee

class EmployeeFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    email = django_filters.CharFilter(lookup_expr='icontains')
    phone = django_filters.CharFilter(lookup_expr='icontains')
    position = django_filters.ChoiceFilter(choices=Employee.POSITION_CHOICE)
    company_name = django_filters.CharFilter(field_name='company_name__name', lookup_expr='icontains')

    class Meta:
        model = Employee
        fields = ['name', 'email', 'phone', 'position', 'company_name']
