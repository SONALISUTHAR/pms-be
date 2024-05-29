from rest_framework import serializers
from api.comment.model import comment
class commentSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=comment
        fields="__all__"