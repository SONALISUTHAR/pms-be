from rest_framework.viewsets import ModelViewSet
from api.Comment.model import Comment
from api.Comment.serializer import CommentSerializer

#filter
from api.Comment.filters import CommentFilter
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend

class commentViewset(ModelViewSet):
    queryset = Comment.objects.all().order_by("-timestamp")
    serializer_class = CommentSerializer

    #filter
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = CommentFilter
    search_fields = ['title', 'description', 'employee__name']
    ordering_fields = ['title', 'description', 'employee__name']