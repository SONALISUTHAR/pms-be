from django.db import models
from api.Address.model import Address
import uuid
from django.contrib.auth.models import User, Group

class Company(models.Model):
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name = models.CharField(max_length=100, unique=True)
    address=models.ForeignKey(Address,on_delete=models.CASCADE, related_name='company_address_FK')
    description=models.TextField(null=True, blank=True)
    type=models.CharField(max_length=100)
    active=models.BooleanField(default=True)
    contact_person=models.CharField(max_length=255)
    contact_phone=models.CharField(max_length=15)
    contact_email=models.EmailField(max_length=50)
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name