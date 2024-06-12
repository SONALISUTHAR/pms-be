import django_filters
from api.Address.model import Address

class AddressFilter(django_filters.FilterSet):
    address = django_filters.CharFilter(lookup_expr='icontains')
    city = django_filters.CharFilter(lookup_expr='icontains')
    state = django_filters.CharFilter(lookup_expr='icontains')
    pincode = django_filters.NumberFilter()

    class Meta:
        model = Address
        fields = ['address', 'city', 'state', 'pincode']
