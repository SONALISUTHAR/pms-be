from rest_framework.viewsets import ModelViewSet
from api.Comment.model import Comment
from api.Comment.serializer import CommentSerializer
class commentViewset(ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer