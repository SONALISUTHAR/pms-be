from rest_framework import serializers
from api.Tasks.model import Tasks
class TasksSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Tasks
        fields="__all__"
