from rest_framework import serializers
from api.Status.model import Status
class StatusSerializer(serializers.ModelSerializer):

    created_by_user = serializers.SerializerMethodField()
    updated_by_user = serializers.SerializerMethodField()

    class Meta:
        model=Status
        #fields="__all__"
        fields=[
            'id',
            'title',
            'description',
            'created_at',
            'updated_at',
            'created_by',
            'created_by_user',
            'updated_by',
            'updated_by_user',
            'timestamp'
        ]

    def get_created_by_user(self, obj):
        if obj.created_by:
            return obj.created_by.first_name
        return
    def get_updated_by_user(self, obj):
        if obj.updated_by:
            return obj.updated_by.first_name
        return