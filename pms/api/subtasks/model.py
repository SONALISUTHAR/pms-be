from django.db import models
from api.tasks.model import tasks

import uuid
class subtasks(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    project=models.CharField(max_length=100)
    tags=models.CharField(max_length=50,choices=(('ontrack','ontrack'),('offtrack','offtrack'),('hold','hold'),('done',('done'))))
    status=models.CharField(max_length=100)
    owner=models.CharField(max_length=50)
    assignee=models.CharField(max_length=15)
    comment=models.TextField()
    tasks=models.ForeignKey(tasks,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title}, {self.status}"