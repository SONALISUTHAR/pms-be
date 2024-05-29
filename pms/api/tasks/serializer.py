from rest_framework import serializers
from api.tasks.model import tasks
class tasksSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=tasks
        fields="__all__"
