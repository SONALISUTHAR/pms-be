from django.db import models
from api.project.model import project
from api.status.model import status
import uuid
class tasks(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    project=models.ForeignKey(project,on_delete=models.CASCADE,related_name='fk_tasks_project')
    tags=models.CharField(max_length=50,choices=(('coding','coding'),('testing','testing'),('developement','developement')))
    status=models.ForeignKey(status,on_delete=models.CASCADE)
    owner=models.CharField(max_length=50)
    assignee=models.CharField(max_length=15)
    comment=models.TextField()
    