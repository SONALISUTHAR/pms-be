from django.db import models
import uuid
from api.Employee.model import Employee
from api.Company.model import Company
from django.contrib.auth.models import User
class Address(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    address=models.CharField(max_length=200,null=False,blank=False)
    city=models.CharField(max_length=100,null=False,blank=False)
    state=models.CharField(max_length=100,null=False,blank=False)
    pincode=models.IntegerField(null=False,blank=False)
    company=models.ForeignKey(Company, on_delete=models.CASCADE, related_name='address_company_fk')
    employee=models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='address_employee_fk')
    created_by=models.ForeignKey(User, on_delete=models.CASCADE, related_name='address_createdbyUser_fk')
    updated_by=models.ForeignKey(User, on_delete=models.CASCADE, related_name='address_updatedbyUser_fk')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.address}"