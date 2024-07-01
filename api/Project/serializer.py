from rest_framework import serializers
from api.Project.model import Project
class ProjectSerializer(serializers.ModelSerializer):

    status_title = serializers.SerializerMethodField()
    company_name = serializers.SerializerMethodField()
    employee_name = serializers.SerializerMethodField()
    employee = serializers.SerializerMethodField()

    class Meta:
        model=Project
        #fields="__all__"
        fields=[
            'id',
            'title',
            'description',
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
            'employee_name',
            'updated_by',
            'employee',
            'timestamp'
        ]

    def get_status_title(self, obj):
        if obj.status:
            return obj.status.title
        return
    def get_company_name(self, obj):
        if obj.company:
            return obj.company.name
        return
    def get_employee_name(self, obj):
        if obj.created_by:
            return obj.created_by.name
        return
    def get_employee(self, obj):
        if obj.updated_by:
            return obj.updated_by.name
        return