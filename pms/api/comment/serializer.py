from rest_framework import serializers
from api.Comment.model import Comment
class CommentSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Comment
        fields="__all__"