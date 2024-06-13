from django.db import models
from api.Company.model import Company
import uuid
from api.Employee.model import Employee
from api.Status.model import Status

class Project(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    # TYPE_CHOICES = [
    #     ('on_hold', 'on_hold'),
    #     ('in_progress', 'in_progress'),
    #     ('completed', 'completed'),
    #     ('pending', 'pending'),
    #     ('cancelled', 'cancelled'),
    #     ('approved', 'approved'),
    #     ('rejected', 'rejected'),
    # ]
    status=models.ForeignKey(Status,on_delete=models.CASCADE, related_name='project_status_FK')
    #tags=models.CharField(max_length=50,choices=(('Departement head','dh'),('manger','manger'),('employee','employee')))
    company_name=models.ForeignKey(Company,on_delete=models.CASCADE, related_name='project_company_FK')
    PRIORITY_CHOICES =[
        ('high','high'),
        ('low','low'),
        ('medium','medium'),
        ('highest','highest'),
    ]
    priority= models.CharField(max_length=20, choices=PRIORITY_CHOICES)
    due_Date = models.DateField()
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='project_createdBy_employee_FK')
    updated_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='project_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"
