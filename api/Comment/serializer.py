from rest_framework import serializers
from api.Comment.model import Comment
class CommentSerializer(serializers.ModelSerializer):

    created_by_employee = serializers.SerializerMethodField()
    updated_by_employee = serializers.SerializerMethodField()
    task_title = serializers.SerializerMethodField()
    subtask_title = serializers.SerializerMethodField()


    class Meta:
        model=Comment
        #fields="__all__"
        fields=[
            'id',
            'title',
            'description',
            'task',
            'task_title',
            'subtask',
            'subtask_title',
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
    def get_task_title(self, obj):
        if obj.task:
            return obj.task.title
        return
    def get_subtask_title(self, obj):
        if obj.subtask:
            return obj.subtask.title
        return