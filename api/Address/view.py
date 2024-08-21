from rest_framework.viewsets import ModelViewSet
from api.Address.model import Address
from api.Address.serializer import AddressSerializer

# Filters
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Address.filters import AddressFilter
from api.Employee.model import Employee
from api.permissions import CustomPermission

class AddressViewset(ModelViewSet):
    serializer_class = AddressSerializer
    permission_classes = [CustomPermission]

    # Filters
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = AddressFilter
    search_fields = ['address', 'city', 'state', 'pincode']
    ordering_fields = ['city', 'state', 'pincode']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all addresses
            return Address.objects.all().order_by("-timestamp")

        try:
            # Get the employee object related to the user
            employee = Employee.objects.get(user=user)
            # Filter addresses by the company associated with the employee's address
            return Address.objects.filter(employee_address_fk=employee).order_by("-timestamp")
        except Employee.DoesNotExist:
            # Handle the case where the user has no associated Employee
            return Address.objects.none()
