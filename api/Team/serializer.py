from rest_framework import serializers
from api.Team.model import Team

class TeamSerializer(serializers.ModelSerializer):

    project_title = serializers.SerializerMethodField()
    created_by_user = serializers.SerializerMethodField()
    updated_by_user = serializers.SerializerMethodField()
    employees_name = serializers.SerializerMethodField(method_name='get_employees_name', read_only=True)
    leader_name = serializers.SerializerMethodField()

    created_by = serializers.PrimaryKeyRelatedField(read_only=True)
    updated_by = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Team
        fields = [
            'id',
            'title',
            'description',
            'project',
            'project_title',
            'leader',
            'leader_name',
            'employees',
            'employees_name',
            'created_at',
            'updated_at',
            'created_by',
            'created_by_user',
            'updated_by',
            'updated_by_user',
        ]

    def create(self, validated_data):
        employees_data = validated_data.pop('employees', [])
        team = Team.objects.create(**validated_data)
        team.employees.set(employees_data)
        return team

    def update(self, instance, validated_data):
        employees_data = validated_data.pop('employees', [])
        instance = super().update(instance, validated_data)
        instance.employees.set(employees_data)
        return instance

    def get_project_title(self, obj):
        if obj.project:
            return obj.project.title
        return None

    def get_created_by_user(self, obj):
        if obj.created_by:
            return obj.created_by.first_name
        return
    def get_updated_by_user(self, obj):
        if obj.updated_by:
            return obj.updated_by.first_name
        return

    def get_employees_name(self, obj):
        return [employee.name for employee in obj.employees.all()]
    
    def get_leader_name(self, obj):
        if obj.leader:
            return obj.leader.name
        return None
