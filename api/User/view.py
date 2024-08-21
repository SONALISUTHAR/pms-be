from django.contrib.auth.models import User, Group, Permission
from api.User.serializers import UserSerializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from api.permissions import CustomPermission

#filter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from api.User.filters import UserFilter

class UserViewset(ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [CustomPermission]

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = UserFilter
    search_fields = ['username', 'first_name', 'last_name', 'email']
    ordering_fields = ['username', 'first_name', 'last_name', 'email']