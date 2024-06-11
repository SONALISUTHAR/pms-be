from django.db import models
from api.Tasks.model import Tasks

import uuid
class Subtasks(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    project=models.CharField(max_length=100)
    tags=models.CharField(max_length=50,choices=(('ontrack','ontrack'),('offtrack','offtrack'),('hold','hold'),('done',('done'))))
    status=models.CharField(max_length=100)
    owner=models.CharField(max_length=50)
    assignee=models.CharField(max_length=15)
    comment=models.TextField()
    tasks=models.ForeignKey(Tasks,on_delete=models.CASCADE, related_name='subtask_task_FK')

    def __str__(self):
        return f"{self.title}, {self.status}"