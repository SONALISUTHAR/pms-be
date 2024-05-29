from django.db import models
from api.company.model import company
import uuid
class Employee(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100,unique=True)
    email=models.EmailField(max_length=50)
    address=models.CharField(max_length=100)
    phone=models.CharField(max_length=10)
    about=models.TextField()
    position=models.CharField(max_length=50,choices=(('MANNGER','MANGER'),('Software Engineer','Sd'),('ProjectLeader','pd')))
    company = models.ForeignKey(company, on_delete=models.CASCADE)

    def __str__(self):
        return self.name