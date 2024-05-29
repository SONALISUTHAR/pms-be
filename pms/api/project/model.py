from django.db import models
from api.Employee.model import Employee
import uuid
class project(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    owner=models.CharField(max_length=50)
    status=models.CharField(max_length=20)
    tags=models.CharField(max_length=50,choices=(('Departement head','dh'),('manger','manger'),('employee','employee')))
    employee=models.ForeignKey(Employee,on_delete=models.CASCADE)

    def __str__(self):
        return self.status

    def __str__(self):
        return f"{self.Employee.name} - {self.owner}"
