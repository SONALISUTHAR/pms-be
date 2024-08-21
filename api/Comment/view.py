from rest_framework.viewsets import ModelViewSet
from api.Comment.model import Comment
from api.Comment.serializer import CommentSerializer
from api.permissions import CustomPermission
#filter
from api.Comment.filters import CommentFilter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class CommentViewset(ModelViewSet):
    queryset = Comment.objects.all().order_by("-timestamp")
    serializer_class = CommentSerializer
    permission_classes = [CustomPermission]

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CommentFilter
    search_fields = ['title', 'description',]
    ordering_fields = ['title', 'description',]