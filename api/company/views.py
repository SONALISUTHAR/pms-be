from rest_framework.viewsets import ModelViewSet
from api.Company.model import Company
from api.Company.serializer import CompanySerializer

class CompanyViewset(ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer