from django.db import models
from api.Company.model import Company
import uuid
from api.Employee.model import Employee
from api.Status.model import Status
from django.contrib.auth.models import User

class Project(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100, null=True, blank=True)
    manager = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='project_employee_FK')
    status=models.ForeignKey(Status,on_delete=models.CASCADE, related_name='project_status_FK')
    company=models.ForeignKey(Company,on_delete=models.CASCADE, related_name='project_company_FK')
    start_date= models.DateField()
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
    created_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='project_createdBy_user_FK')
    updated_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='project_updatedBy_user_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"
