from rest_framework import serializers
from api.ActivityLog.model import ActivityLog


class ActivityLogSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = ActivityLog
        fields = ['id', 'user', 'action', 'model_name', 'object_id', 'object_repr', 'changes', 'timestamp']
        read_only_fields = fields
