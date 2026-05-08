from rest_framework import serializers
from api.Tasks.model import Task

class TasksSerializer(serializers.ModelSerializer):
    project_title = serializers.SerializerMethodField()
    status_title = serializers.SerializerMethodField()
    owner_name = serializers.SerializerMethodField()
    assignee_name = serializers.SerializerMethodField()
    created_by_user = serializers.SerializerMethodField()
    updated_by_user = serializers.SerializerMethodField()
    team_title = serializers.SerializerMethodField()
    blocked_by = serializers.SerializerMethodField()
    blocking = serializers.SerializerMethodField()

    created_by = serializers.PrimaryKeyRelatedField(read_only=True)
    updated_by = serializers.PrimaryKeyRelatedField(read_only=True)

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
            'created_by_user',
            'updated_by',
            'updated_by_user',
            'timestamp',
            'blocked_by',
            'blocking',
        ]

    def get_blocked_by(self, obj):
        return [
            {'id': str(d.depends_on.id), 'title': d.depends_on.title}
            for d in obj.dependencies.select_related('depends_on').all()
        ]

    def get_blocking(self, obj):
        return [
            {'id': str(d.task.id), 'title': d.task.title}
            for d in obj.blocking.select_related('task').all()
        ]

    def get_project_title(self, obj):
        return obj.project.title if obj.project else None

    def get_status_title(self, obj):
        return obj.status.title if obj.status else None

    def get_owner_name(self, obj):
        return obj.owner.first_name if obj.owner else None

    def get_assignee_name(self, obj):
        return obj.assignee.name if obj.assignee else None

    def get_created_by_user(self, obj):
        return obj.created_by.first_name if obj.created_by else None

    def get_updated_by_user(self, obj):
        return obj.updated_by.first_name if obj.updated_by else None

    def get_team_title(self, obj):
        return obj.team.title if obj.team else None
