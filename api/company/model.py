from django.db import models
from api.Address.model import Address
class Company(models.Model):
    company_id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    address=models.ForeignKey(Address,on_delete=models.CASCADE, related_name='company_address_FK')
    description=models.TextField()
    TYPE_CHOICES=[
         ('IT','IT'),
         ('Non IT','Non IT'),
         ('OTHER','OTHER')
    ]
    type=models.CharField(max_length=100,choices=TYPE_CHOICES)
    active=models.BooleanField(default=True)
    owner_name=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.name
