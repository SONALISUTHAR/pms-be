from django.db import models
import uuid



class address(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    # employee=models.CharField(max_length=200,null=False,blank=False)
    address=models.CharField(max_length=200,null=False,blank=False)
    city=models.CharField(max_length=100,null=False,blank=False)
    state=models.CharField(max_length=100,null=False,blank=False)
    pincode=models.IntegerField(null=False,blank=False)


    def __str__(self):
        return f"{self.address}"