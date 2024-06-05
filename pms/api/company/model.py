from django.db import models
from api.Address.model import Address
class Company(models.Model):
    company_id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    address_id=models.ForeignKey(Address,on_delete=models.CASCADE, related_name='company_address_FK')
    description=models.TextField()
    type=models.CharField(max_length=100,choices=(('IT','IT'),('Non IT','Non IT'),('OTHER','OTHER')))
    created_at=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)
    update=models.DateTimeField(auto_now=True)
    owner_name=models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
