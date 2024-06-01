from rest_framework.viewsets import ModelViewSet
from api.address.model import address
from api.address.serializer import addressSerializer
class addressViewset(ModelViewSet):
    queryset = address.objects.all()
    serializer_class = addressSerializer