from rest_framework.viewsets import ModelViewSet
from api.comment.model import comment
from api.comment.serializer import commentSerializer
class commentViewset(ModelViewSet):
    queryset = comment.objects.all()
    serializer_class = commentSerializer