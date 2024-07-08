from django.contrib.auth.models import Permission
from api.Permission.serializer import PermissionSerializer
from rest_framework.viewsets import ModelViewSet

class PermissionViewset(ModelViewSet):
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer