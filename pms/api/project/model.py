from django.db import models
from api.company.model import company
import uuid
class project(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    status=models.CharField(max_length=20)
    tags=models.CharField(max_length=50,choices=(('Departement head','dh'),('manger','manger'),('employee','employee')))
    Owner_name=models.ForeignKey(company,on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.title}, {self.Owner_name}"
