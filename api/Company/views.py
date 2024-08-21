from rest_framework.viewsets import ModelViewSet
from api.Company.model import Company
from api.Company.serializer import CompanySerializer

# filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Company.filters import CompanyFilter
from api.permissions import CustomPermission
from api.Employee.model import Employee

class CompanyViewset(ModelViewSet):
    queryset = Company.objects.all().order_by("-timestamp")
    serializer_class = CompanySerializer
    permission_classes = [CustomPermission]

    # filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CompanyFilter
    search_fields = ['name', 'description', 'contact_person']
    ordering_fields = ['name', 'type', 'created_at']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all companies
            return Company.objects.all()

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            return Company.objects.filter(id=employee.company.id)
        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Company.objects.none()
