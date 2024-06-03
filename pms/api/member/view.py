from rest_framework.viewsets import ModelViewSet
from api.member.model import member
from api.member.serializer import memberSerializer
class memberViewset(ModelViewSet):
    queryset = member.objects.all()
    serializer_class = memberSerializer