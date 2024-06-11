from django.db import models
from api.Project.model import Project
from api.Status.model import Status
import uuid
class Tasks(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name='fk_tasks_project')
    tags=models.CharField(max_length=50,choices=(('coding','coding'),('testing','testing'),('developement','developement')))
    status=models.ForeignKey(Status,on_delete=models.CASCADE, related_name='task_status_FK')
    owner=models.CharField(max_length=50)
    assignee=models.CharField(max_length=15)
    comment=models.TextField()
    priority= models.CharField(max_length=20, choices=(('high','high'),('low','low'),('medium','medium')))
    due_Date = models.DateField()
    
    def __str__(self):
        return f"{self.title}"