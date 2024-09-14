from rest_framework.viewsets import ModelViewSet
from api.Address.model import Address
from api.Address.serializer import AddressSerializer

# Filters
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Address.filters import AddressFilter
from api.Employee.model import Employee
from api.permissions import CustomPermission
from rest_framework.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404

class AddressViewset(ModelViewSet):
    serializer_class = AddressSerializer
    permission_classes = [CustomPermission]

    # Filters
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = AddressFilter
    search_fields = ['address', 'city', 'state', 'pincode']
    ordering_fields = ['city', 'state', 'pincode']

    # def get_queryset(self):
    #     user = self.request.user

    #     if user.is_superuser:
    #         # Superuser can access all addresses
    #         return Address.objects.all().order_by("-updated_at")

    #     try:
    #         # Get the employee object related to the user
    #         employee = get_object_or_404(Employee, user=user)
            
    #         # Get the company related to the employee
    #         company = employee.company

    #         # Return addresses related to the company
    #         return Address.objects.filter(company=company).order_by("-updated_at")

    #     except Employee.DoesNotExist:
    #         # Handle the case where the user has no associated Employee
    #         raise PermissionDenied("You do not have permission to view this resource.")

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            # Superuser can access all addresses
            return Address.objects.all().order_by("-updated_at")

        # Check if the user belongs to the 'backoffice' group
        if user.groups.filter(name='backoffice').exists():
            try:
                # Get the employee object related to the user
                employee = get_object_or_404(Employee, user=user)
                
                # Get the company related to the employee
                company = employee.company

                # Return addresses related to the company
                return Address.objects.filter(company=company).order_by("-updated_at")
            except Employee.DoesNotExist:
                # If the user does not have an associated Employee, raise permission denied
                raise PermissionDenied("You do not have permission to view this resource.")

        # For other users, return an empty queryset and raise a permission denied exception
        raise PermissionDenied("You do not have permission to view this resource.")