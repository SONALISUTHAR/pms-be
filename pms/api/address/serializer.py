from rest_framework import serializers
from api.address.model import address
class addressSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=address
        fields="__all__"