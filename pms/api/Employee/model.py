from django.db import models
from api.Company.model import Company
from api.Address.model import Address
import uuid
class Employee(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100,unique=True)
    email=models.EmailField(max_length=50)
    address_id=models.ForeignKey(Address,on_delete=models.CASCADE, related_name='employee_address_fk')
    phone=models.CharField(max_length=10)
    about=models.TextField()
    position=models.CharField(max_length=50,choices=(('MANNGER','MANGER'),('Software Engineer','Sd'),('ProjectLeader','pd')))
    company_name = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employee_company_fk')

    def __str__(self):
        return self.name