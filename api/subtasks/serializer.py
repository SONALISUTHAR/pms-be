from rest_framework import serializers
from api.Subtasks.model import Subtasks
class SubtasksSerializer(serializers.ModelSerializer):
    class Meta:
        model=Subtasks
        fields="__all__"
