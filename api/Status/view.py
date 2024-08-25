from rest_framework.viewsets import ModelViewSet
from api.Status.model import Status
from api.Status.serializer import StatusSerializer
from api.permissions import CustomPermission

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