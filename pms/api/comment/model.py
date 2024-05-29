from django.db import models
import uuid
class comment(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    title=models.CharField(max_length=80)
    description=models.CharField(max_length=100)
    tages=models.CharField(max_length=70)

