from rest_framework import serializers
from api.project.model import project
class projectSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=project
        fields="__all__"
