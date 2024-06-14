from rest_framework import serializers
from api.Status.model import Status
class StatusSerializer(serializers.ModelSerializer):

    employee_name = serializers.SerializerMethodField()
    employee = serializers.SerializerMethodField()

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
            'employee_name',
            'updated_by',
            'employee',
            'timestamp'
        ]

    def get_employee_name(self, obj):
        if obj.created_by:
            return obj.created_by.name
        return
    def get_employee(self, obj):
        if obj.updated_by:
            return obj.updated_by.name
        return