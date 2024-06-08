from django.db import models
import uuid
from api.Employee.model import Employee
class Comment(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=80)
    description=models.CharField(max_length=100)
    #tages=models.CharField(max_length=70)
    employee=models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='comment_employee_FK')

    def __str__(self):
        return f"{self.title}"