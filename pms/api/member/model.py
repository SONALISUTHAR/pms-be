from django.db import models
from api.status.model import status
# from api.address.model import address
import uuid


class member(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    name=models.CharField(max_length=100)
    email=models.EmailField()
    #roles = models.ForeignKey(status, on_delete=models.CASCADE)
    groups=models.CharField(max_length=60)
    shared=models.CharField(max_length=50)
    current_rate=models.IntegerField()
    phone_number=models.BigIntegerField()
    # address_id=models.ForeignKey(address,on_delete=models.CASCADE, related_name='employee')

    def __str__(self):
        return self.roles

    # def __str__(self):
    #     return f"{self.employee.name} - {self.owner}"