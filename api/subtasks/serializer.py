from rest_framework import serializers
from api.Subtasks.model import Subtasks
class SubtasksSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Subtasks
        fields="__all__"
