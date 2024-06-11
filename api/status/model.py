from django.db import models
import uuid
from api.Employee.model import Employee

class Status(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    STATUS_CHOICES = [
        ('on_hold', 'on_hold'),
        ('in_progress', 'in_progress'),
        ('completed', 'completed'),
        ('pending', 'pending'),
        ('cancelled', 'cancelled'),
        ('approved', 'approved'),
        ('rejected', 'rejected'),
    ]
    title=models.CharField(max_length=100, choices=STATUS_CHOICES)
    description=models.CharField(max_length=100)
    roles=models.CharField(max_length=50)
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='status_createdBy_employee_FK')
    updated_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='status_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title