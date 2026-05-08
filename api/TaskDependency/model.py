from django.db import models
from django.core.exceptions import ValidationError
from api.Tasks.model import Task
import uuid


class TaskDependency(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='dependencies')
    depends_on = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='blocking')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('task', 'depends_on')

    def clean(self):
        if self.task == self.depends_on:
            raise ValidationError("A task cannot depend on itself.")
        # prevent circular: if depends_on already depends on task
        if TaskDependency.objects.filter(task=self.depends_on, depends_on=self.task).exists():
            raise ValidationError("Circular dependency detected.")

    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.task} depends on {self.depends_on}"
