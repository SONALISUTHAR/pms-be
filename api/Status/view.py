from rest_framework.viewsets import ModelViewSet
from api.Status.model import Status
from api.Status.serializer import StatusSerializer
from api.permissions import CustomPermission
from rest_framework.exceptions import PermissionDenied

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Status.filters import StatusFilter

class StatusViewset(ModelViewSet):
    queryset = Status.objects.all().order_by("-timestamp")
    serializer_class = StatusSerializer
    permission_classes = [CustomPermission]

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = StatusFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'description']

    # def get_queryset(self):
    #     user = self.request.user

    #     if user.is_superuser:
    #         # Superuser can access all statuses
    #         return Status.objects.all().order_by("-timestamp")

    #     # Check if the user belongs to the 'backoffice' group
    #     if user.groups.filter(name='backoffice').exists():
    #         # Backoffice users can access all statuses
    #         return Status.objects.all().order_by("-timestamp")

    #     # For other users, return no statuses and raise a permission denied exception
    #     raise PermissionDenied("You do not have permission to view this resource.")