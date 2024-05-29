from rest_framework import serializers
from api.status.model import status
class statusSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=status
        fields="__all__"
