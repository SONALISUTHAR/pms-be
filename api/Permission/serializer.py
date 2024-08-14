from rest_framework import serializers
from django.contrib.auth.models import Permission

class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = '__all__'

class GroupPermissionsSerializer(serializers.Serializer):
    group_name = serializers.CharField()
    permissions = PermissionSerializer(many=True)