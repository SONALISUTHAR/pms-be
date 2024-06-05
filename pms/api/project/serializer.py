from rest_framework import serializers
from api.Project.model import Project
class ProjectSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model=Project
        fields="__all__"
