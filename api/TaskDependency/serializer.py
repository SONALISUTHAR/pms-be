from rest_framework import serializers
from api.TaskDependency.model import TaskDependency


class TaskDependencySerializer(serializers.ModelSerializer):
    task_title = serializers.CharField(source='task.title', read_only=True)
    depends_on_title = serializers.CharField(source='depends_on.title', read_only=True)

    class Meta:
        model = TaskDependency
        fields = ['id', 'task', 'task_title', 'depends_on', 'depends_on_title', 'created_at']

    def validate(self, attrs):
        task = attrs.get('task')
        depends_on = attrs.get('depends_on')
        if task == depends_on:
            raise serializers.ValidationError("A task cannot depend on itself.")
        if TaskDependency.objects.filter(task=depends_on, depends_on=task).exists():
            raise serializers.ValidationError("Circular dependency detected.")
        if TaskDependency.objects.filter(task=task, depends_on=depends_on).exists():
            raise serializers.ValidationError("This dependency already exists.")
        return attrs
