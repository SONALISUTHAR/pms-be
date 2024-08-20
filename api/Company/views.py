from rest_framework.viewsets import ModelViewSet
from api.Company.model import Company
from api.Company.serializer import CompanySerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.Company.filters import CompanyFilter
# from api.permissions import CompanyBasedPermission

class CompanyViewset(ModelViewSet):
    queryset = Company.objects.all().order_by("-timestamp")
    serializer_class = CompanySerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CompanyFilter
    search_fields = ['name', 'description', 'contact_person']
    ordering_fields = ['name', 'type', 'created_at']