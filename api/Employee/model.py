from django.db import models
from api.Company.model import Company
from api.Address.model import Address
from api.Position.model import Position
import uuid

class Employee(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100,unique=True)
    email=models.EmailField(max_length=50)
    address=models.ForeignKey(Address,on_delete=models.CASCADE, related_name='employee_address_fk')
    phone=models.CharField(max_length=10)
    about=models.TextField()
    # POSITION_CHOICE=[
    #     ('MANNGER','MANGER'),
    #     ('Software Engineer','Software Engineer'),
    #     ('ProjectLeader','ProjectLeader'),
    #     ('Human Resources Manager','HR'),
    #     ('Accountant','Accountant'),
    #     ('Graphic Designer','Graphic Designer'),
    #     ('Administrative Assistant','Administrative Assistant')
    # ]
    position=models.ForeignKey(Position, on_delete=models.CASCADE, related_name='employee_position_fk')
    company_name = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='employee_company_fk')
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
