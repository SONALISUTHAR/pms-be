from django.db import models
import uuid
from api.Employee.model import Employee
from api.Project.model import Project
from django.contrib.auth.models import User

class Team(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=220)
    description=models.CharField(max_length=225)
    project = models.ForeignKey(Project,on_delete=models.CASCADE, related_name='team_project_FK')
    leader = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name= 'team_leader_employee_FK')
    employees = models.ManyToManyField(Employee, related_name='team_employee_FK')
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='team_createdBy_employee_FK')
    updated_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='team_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"