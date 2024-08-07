from django.db import models
import uuid
from api.Employee.model import Employee
from django.contrib.auth.models import User

class Status(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100, null=True, blank=True)
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='status_createdBy_employee_FK')
    updated_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='status_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title