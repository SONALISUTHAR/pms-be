from rest_framework.viewsets import ModelViewSet
from api.Team.model import Team
from api.Team.serializer import TeamSerializer

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class TeamViewset(ModelViewSet):
    queryset=Team.objects.all().order_by("-timestamp")
    serializer_class=TeamSerializer


    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = {
        'title': ['exact'],
        'description': ['exact'],
    }
    search_fields = ['title', 'description']
