from rest_framework import serializers
from api.subtasks.model import subtasks
class subtasksSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=subtasks
        fields="__all__"
