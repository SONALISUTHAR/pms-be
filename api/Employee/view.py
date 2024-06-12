from rest_framework.viewsets import ModelViewSet
from api.Employee.model import Employee
from api.Employee.serializer import EmployeeSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Employee.filters import EmployeeFilter
from rest_framework.filters import SearchFilter

class EmployeeViewset(ModelViewSet):
    queryset = Employee.objects.all().order_by("-timestamp")
    serializer_class = EmployeeSerializer

    #filter
    filter_backends = [SearchFilter]
    search_fields = ['name', 'email', 'position']