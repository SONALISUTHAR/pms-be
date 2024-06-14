from django.db import models
import uuid
# from api.Employee.model import Employee

class Position(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    tag = models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now=True)
    updated_at=models.DateTimeField(auto_now=True)
    # created_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='position_createdBy_employee_FK')
    # updated_by = models.ForeignKey(Employee,on_delete=models.CASCADE, related_name='position_updatedBy_employee_FK')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title