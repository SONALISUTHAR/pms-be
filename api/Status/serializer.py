from rest_framework import serializers
from api.Status.model import Status
class StatusSerializer(serializers.ModelSerializer):

    created_by_employee = serializers.SerializerMethodField()
    updated_by_employee = serializers.SerializerMethodField()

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
            'created_by_employee',
            'updated_by',
            'updated_by_employee',
            'timestamp'
        ]

    def get_created_by_employee(self, obj):
        if obj.created_by:
            return obj.created_by.name
        return
    def get_updated_by_employee(self, obj):
        if obj.updated_by:
            return obj.updated_by.name
        return