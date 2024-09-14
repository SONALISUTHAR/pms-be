from django.contrib.auth.models import User, Group, Permission
from api.User.serializers import UserSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from api.permissions import CustomPermission
from api.Employee.model import Employee
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.User.filters import UserFilter

class UserViewset(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [CustomPermission]

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = UserFilter
    search_fields = ['username', 'first_name', 'last_name', 'email']
    ordering_fields = ['username', 'first_name', 'last_name', 'email']



    def get_queryset(self):
            user = self.request.user

            # Superuser can see all users
            if user.is_superuser: 
                return User.objects.all()

            # Check if the user belongs to the 'backoffice' group
            if user.groups.filter(name='backoffice').exists():
                try:
                    # Get the employee record for the user
                    employee = Employee.objects.get(user=user)
                    company = employee.company

                    # Return users belonging to the same company
                    return User.objects.filter(employee_user_fk__company=company)
                except Employee.DoesNotExist:
                    # If the user doesn't belong to a company, raise 403 Forbidden
                    raise PermissionDenied("You do not have permission to view this resource.")

            # Non-superusers and non-backoffice users cannot see any users
            raise PermissionDenied("You do not have permission to view this resource.")