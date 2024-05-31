from rest_framework import serializers
from api.member.model import member
class memberSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=member
        fields="__all__"