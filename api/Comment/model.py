from django.db import models
import uuid
from api.Tasks.model import Task
from api.Subtasks.model import Subtask
from api.Project.model import Project
from django.contrib.auth.models import User

class Comment(models.Model):
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title       = models.CharField(max_length=80)
    description = models.TextField(null=True, blank=True)
    project     = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='comment_project_FK', null=True, blank=True)
    task        = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='comment_task_FK', null=True, blank=True)
    subtask     = models.ForeignKey(Subtask, on_delete=models.CASCADE, related_name='comment_subtask_FK', null=True, blank=True)
    mentions    = models.ManyToManyField(User, related_name='comment_mentions', blank=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)
    created_by  = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comment_createdBy_employee_FK')
    updated_by  = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comment_updatedBy_employee_FK')
    timestamp   = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"
