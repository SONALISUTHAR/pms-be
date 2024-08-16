from django.contrib.auth.models import User, Group, Permission
from api.User.serializers import UserSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.User.filters import UserFilter

class UserViewset(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = UserFilter
    search_fields = ['username', 'first_name', 'last_name', 'email']
    ordering_fields = ['username', 'first_name', 'last_name', 'email']



class UserCreateView(APIView):
    def post(self, request, user_type, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({"error": "Username and password are required."}, status=status.HTTP_400_BAD_REQUEST)

        # Ensure group name is in lowercase
        group_name = user_type.lower()

        # Define permissions for company and employee groups
        company_permissions = [
            36, 68, 44, 45, 46, 47, 48, 37, 38, 39, 40, 53, 54, 55, 56, 49, 50, 51,
            52, 61, 63, 64, 57, 58, 59, 60, 69, 70, 71, 72, 12, 16
        ]
        employee_permissions = [
            36, 68, 44, 48, 40, 56, 49, 50, 51, 52, 61, 62, 63, 64, 57, 58, 59, 60,
            72, 76, 12, 16, 80
        ]

        # Check if the group exists, if not, create it
        group, created = Group.objects.get_or_create(name=group_name)

        if created:
            # Assign permissions to the group based on user_type
            if group_name == 'company':
                permissions = company_permissions
            elif group_name == 'employee':
                permissions = employee_permissions
            else:
                permissions = []

            # Add the permissions to the group
            if permissions:
                permission_objects = Permission.objects.filter(id__in=permissions)
                group.permissions.set(permission_objects)

        # Create the user and assign them to the group
        user = User.objects.create_user(username=username, password=password)
        user.groups.add(group)

        return Response({"message": f"User '{username}' created and added to group '{group_name}'."}, status=status.HTTP_201_CREATED)