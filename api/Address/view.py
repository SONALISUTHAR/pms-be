from rest_framework.viewsets import ModelViewSet
from api.Address.model import Address
from api.Address.serializer import AddressSerializer
#filter
from api.Address.filters import AddressFilter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend


class AddressViewset(ModelViewSet):
    queryset = Address.objects.all().order_by("-timestamp")
    serializer_class = AddressSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = AddressFilter
    search_fields = ['address', 'city', 'state', 'pincode']
    ordering_fields = ['city', 'state', 'pincode']