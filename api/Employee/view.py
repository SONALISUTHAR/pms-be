from rest_framework.viewsets import ModelViewSet
from api.Employee.model import Employee
from api.Employee.serializer import EmployeeSerializer

# Filters
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Employee.filters import EmployeeFilter
from api.permissions import CustomPermission
from api.Company.model import Company

class EmployeeViewset(ModelViewSet):
    serializer_class = EmployeeSerializer
    permission_classes = [CustomPermission]

    # Filters
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = EmployeeFilter
    search_fields = ['name', 'email']
    ordering_fields = ['name', 'email', 'created_at']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all employees
            return Employee.objects.all().order_by("-timestamp")

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            user_groups = user.groups.values_list('name', flat=True)

            if 'backoffice' in user_groups or 'projectManager' in user_groups or 'teamLeader' in user_groups or 'employee' in user_groups:
                # Backoffice, Project Manager, and Team Leader users can access all employees within the same company
                return Employee.objects.filter(company=employee.company).order_by("-timestamp")

            else:
                # Default: return no employees if the user has no applicable group
                return Employee.objects.none()

        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Employee.objects.none()
