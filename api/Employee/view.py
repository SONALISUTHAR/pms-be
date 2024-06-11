from rest_framework.viewsets import ModelViewSet
from api.Employee.model import Employee
from api.Employee.serializer import EmployeeSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Employee.filters import EmployeeFilter

class EmployeeViewset(ModelViewSet):
    queryset = Employee.objects.all().order_by("-timestamp")
    serializer_class = EmployeeSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = EmployeeFilter
    search_fields = ['name', 'email', 'phone', 'position', 'company_name']
    ordering_fields = ['name', 'email', 'phone', 'position', 'company_name']