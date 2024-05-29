from rest_framework.viewsets import ModelViewSet
from api.status.model import status
from api.status.serializer import statusSerializer
class statusViewset(ModelViewSet):
    queryset = status.objects.all()
    serializer_class = statusSerializer