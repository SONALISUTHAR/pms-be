from rest_framework import serializers
from api.Comment.model import Comment
from django.contrib.auth.models import User

class CommentSerializer(serializers.ModelSerializer):
    created_by_user  = serializers.SerializerMethodField()
    updated_by_user  = serializers.SerializerMethodField()
    task_title       = serializers.SerializerMethodField()
    subtask_title    = serializers.SerializerMethodField()
    project_title    = serializers.SerializerMethodField()
    mention_ids      = serializers.PrimaryKeyRelatedField(
        many=True, queryset=User.objects.all(), source='mentions', write_only=True, required=False
    )
    mentions_detail  = serializers.SerializerMethodField()

    created_by = serializers.PrimaryKeyRelatedField(read_only=True)
    updated_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model  = Comment
        fields = [
            'id', 'title', 'description',
            'project', 'project_title',
            'task', 'task_title',
            'subtask', 'subtask_title',
            'mention_ids', 'mentions_detail',
            'created_at', 'updated_at',
            'created_by', 'created_by_user',
            'updated_by', 'updated_by_user',
            'timestamp',
        ]

    def get_created_by_user(self, obj):
        return obj.created_by.username if obj.created_by else None

    def get_updated_by_user(self, obj):
        return obj.updated_by.username if obj.updated_by else None

    def get_task_title(self, obj):
        return obj.task.title if obj.task else None

    def get_subtask_title(self, obj):
        return obj.subtask.title if obj.subtask else None

    def get_project_title(self, obj):
        return obj.project.title if obj.project else None

    def get_mentions_detail(self, obj):
        return [{'id': u.id, 'username': u.username} for u in obj.mentions.all()]
