from django.contrib.auth.models import User
from api.User.serializers import UserSerializer
from rest_framework.viewsets import ModelViewSet

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.User.filters import UserFilter

class UserViewset(ModelViewSet):
    queryset = User.objects.all().order_by("-timestamp")
    serializer_class = UserSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = UserFilter
    search_fields = ['username', 'first_name', 'last_name', 'email']
    ordering_fields = ['username', 'first_name', 'last_name', 'email']