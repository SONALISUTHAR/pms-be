from django.db import models
import uuid
class Status(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    roles=models.CharField(max_length=50)

    def __str__(self):
        return self.title