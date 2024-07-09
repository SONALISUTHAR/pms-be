from rest_framework import serializers
from api.Tasks.model import Task

class TasksSerializer(serializers.ModelSerializer):
    project_title = serializers.SerializerMethodField()
    status_title = serializers.SerializerMethodField()
    owner_name = serializers.SerializerMethodField()
    assignee_name = serializers.SerializerMethodField()
    created_by_employee = serializers.SerializerMethodField()
    updated_by_employee = serializers.SerializerMethodField()
    team_title = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'project',
            'project_title',
            'tags',
            'status',
            'status_title',
            'owner',
            'owner_name',
            'assignee',
            'assignee_name',
            'team',
            'team_title',
            'comment',
            'priority',
            'due_Date',
            'created_at',
            'updated_at',
            'created_by',
            'created_by_employee',
            'updated_by',
            'updated_by_employee',
            'timestamp'
        ]

    def get_project_title(self, obj):
        return obj.project.title if obj.project else None

    def get_status_title(self, obj):
        return obj.status.title if obj.status else None

    def get_owner_name(self, obj):
        return obj.owner.name if obj.owner else None

    def get_assignee_name(self, obj):
        return obj.assignee.name if obj.assignee else None

    def get_created_by_employee(self, obj):
        return obj.created_by.name if obj.created_by else None

    def get_updated_by_employee(self, obj):
        return obj.updated_by.name if obj.updated_by else None

    def get_team_title(self, obj):
        return obj.team.title if obj.team else None
