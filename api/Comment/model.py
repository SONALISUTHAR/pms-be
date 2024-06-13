from django.db import models
import uuid
from api.Employee.model import Employee
from api.Project.model import Project
from api.Tasks.model import Tasks

class Comment(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=80)
    description=models.CharField(max_length=100)
    task = models.ForeignKey(Project,on_delete=models.CASCADE, related_name='comment_project_FK')
    subtask = models.ForeignKey(Tasks,on_delete=models.CASCADE, related_name='comment_Tasks_FK')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='comment_createdBy_employee_FK')
    updated_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='comment_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)



    #tages=models.CharField(max_length=70)
    # employee=models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='comment_employee_FK')


    def __str__(self):
        return f"{self.title}"