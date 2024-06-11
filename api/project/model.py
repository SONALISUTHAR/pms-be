from django.db import models
from api.Company.model import Company
import uuid
class Project(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    status=models.CharField(max_length=20)
    tags=models.CharField(max_length=50,choices=(('Departement head','dh'),('manger','manger'),('employee','employee')))
    owner_name=models.ForeignKey(Company,on_delete=models.CASCADE, related_name='project_company_FK')

    def __str__(self):
        return f"{self.title}, {self.status}"
