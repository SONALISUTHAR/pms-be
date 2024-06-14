from rest_framework import serializers
from api.Tasks.model import Tasks
class TasksSerializer(serializers.ModelSerializer):

    project_title = serializers.SerializerMethodField()
    status_title = serializers.SerializerMethodField()
    owner_name = serializers.SerializerMethodField()
    assignee_name = serializers.SerializerMethodField()
    employee_name = serializers.SerializerMethodField()
    employee = serializers.SerializerMethodField()

    class Meta:
        model=Tasks
        #fields="__all__"
        fields=[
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
            'comment',
            'priority',
            'due_Date',
            'created_at',
            'updated_at',
            'created_by',
            'employee_name',
            'updated_by',
            'employee',
            'timestamp'
        ]


    def get_project_title(self, obj):
        if obj.project:
            return obj.project.title
        return
    def get_status_title(self, obj):
        if obj.status:
            return obj.status.title
        return
    def get_owner_name(self, obj):
        if obj.owner:
            return obj.owner.name
        return
    def get_assignee_name(self, obj):
        if obj.assignee:
            return obj.assignee.name
        return
    def get_employee_name(self, obj):
        if obj.created_by:
            return obj.created_by.name
        return
    def get_employee(self, obj):
        if obj.updated_by:
            return obj.updated_by.name
        return
