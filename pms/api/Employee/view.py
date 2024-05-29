from rest_framework.viewsets import ModelViewSet
from api.Employee.model import Employee
from api.Employee.serializer import EmployeeSerializer
class EmployeeViewset(ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer