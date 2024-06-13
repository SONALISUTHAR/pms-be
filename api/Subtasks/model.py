from django.db import models
from api.Tasks.model import Tasks
from api.Project.model import Project
from api.Employee.model import Employee
from api.Status.model import Status
import uuid

class Subtasks(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    project=models.ForeignKey(Project,on_delete=models.CASCADE, related_name='subtask_project_FK')
    # TYPE_CHOICES = [
    #     ('on_hold', 'on_hold'),
    #     ('in_progress', 'in_progress'),
    #     ('completed', 'completed'),
    #     ('pending', 'pending'),
    #     ('cancelled', 'cancelled'),
    #     ('approved', 'approved'),
    #     ('rejected', 'rejected'),
    # ]
    status=models.ForeignKey(Status,on_delete=models.CASCADE, related_name='subtask_Status_FK')
    owner=models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='subtask_owner_employee_FK')
    assignee=models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='subtask_assign_employee_FK')
    # comment=models.TextField()
    tasks=models.ForeignKey(Tasks,on_delete=models.CASCADE, related_name='subtask_task_FK')
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='subtask_createdBy_employee_FK')
    updated_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='subtask_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title}"