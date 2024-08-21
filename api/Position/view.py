from rest_framework.viewsets import ModelViewSet
from api.Position.model import Position
from api.Position.serializer import PositionSerializer
#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Position.filters import PositionFilter
from api.permissions import CustomPermission

class PositionViewset(ModelViewSet):
    queryset = Position.objects.all().order_by("-timestamp")
    serializer_class = PositionSerializer
    permission_classes = [CustomPermission]
    

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = PositionFilter
    search_fields = ['title', 'description']
    ordering_fields = ['title', 'description']
