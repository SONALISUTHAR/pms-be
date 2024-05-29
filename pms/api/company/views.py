from rest_framework.viewsets import ModelViewSet
from api.company.model import company
from api.company.serializer import CompanySerializer
class CompanyViewset(ModelViewSet):
    queryset = company.objects.all()
    serializer_class = CompanySerializer