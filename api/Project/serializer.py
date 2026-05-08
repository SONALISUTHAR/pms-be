from rest_framework import serializers
from api.Project.model import Project
class ProjectSerializer(serializers.ModelSerializer):

    status_title = serializers.SerializerMethodField()
    company_name = serializers.SerializerMethodField()
    created_by_user = serializers.SerializerMethodField()
    updated_by_user = serializers.SerializerMethodField()
    manager_name = serializers.SerializerMethodField()
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)
    updated_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=Project
        fields=[
            'id',
            'title',
            'description',
            'manager',
            'manager_name',
            'status',
            'status_title',
            'company',
            'company_name',
            'start_date',
            'priority',
            'due_Date',
            'created_at',
            'updated_at',
            'created_by',
            'created_by_user',
            'updated_by',
            'updated_by_user',
            'timestamp',
        ]

    def get_status_title(self, obj):
        if obj.status:
            return obj.status.title
        return
    def get_company_name(self, obj):
        if obj.company:
            return obj.company.name
        return
    def get_created_by_user(self, obj):
        if obj.created_by:
            return obj.created_by.first_name
        return
    def get_updated_by_user(self, obj):
        if obj.updated_by:
            return obj.updated_by.first_name
        return
    def get_manager_name(self, obj):
        if obj.manager:
            return obj.manager.name
        return