from django.db import models
from api.Project.model import Project
from api.Status.model import Status
from api.Employee.model import Employee
from api.Team.model import Team
from django.contrib.auth.models import User
import uuid


class Task(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100, null=True, blank=True)
    project=models.ForeignKey(Project,on_delete=models.CASCADE,related_name='fk_tasks_project')
    TAGS_CHOICES =[
       ('coding','coding'),
       ('testing','testing'),
       ('development','development'),
    ]
    tags=models.CharField(max_length=50,choices=TAGS_CHOICES)
    status=models.ForeignKey(Status,on_delete=models.CASCADE, related_name='task_status_FK')
    owner=models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='task_owner_employee_FK')
    assignee=models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='task_assign_employee_FK')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='task_team_FK')
    comment=models.TextField()
    PRIORITY_CHOICES =[
        ('high','high'),
        ('low','low'),
        ('medium','medium'),
    ]
    priority= models.CharField(max_length=20, choices=PRIORITY_CHOICES)
    due_Date = models.DateField()
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='task_createdBy_employee_FK')
    updated_by = models.ForeignKey(User,on_delete=models.CASCADE, related_name='task_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title}"