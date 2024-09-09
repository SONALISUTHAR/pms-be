from django.contrib.auth.models import Group
from api.Role.serializer import RoleSerializer
from rest_framework.viewsets import ModelViewSet
from api.permissions import CustomPermission
from rest_framework.exceptions import PermissionDenied

class RoleViewset(ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = RoleSerializer
    permission_classes = [CustomPermission]

    def get_queryset(self):
        user = self.request.user

        # Superuser can see all roles
        if user.is_superuser:
            return Group.objects.all()

        # Check if the user belongs to the 'backoffice' group
        if user.groups.filter(name='backoffice').exists():
            return Group.objects.all()

        # Non-superusers and non-backoffice users cannot access any roles
        raise PermissionDenied("You do not have permission to view this resource.")