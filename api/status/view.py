from rest_framework.viewsets import ModelViewSet
from api.Status.model import Status
from api.Status.serializer import StatusSerializer
class StatusViewset(ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer