from django.db import models
class company(models.Model):
    company_id=models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    location=models.CharField(max_length=50)
    about=models.TextField()
    type=models.CharField(max_length=100,choices=(('IT','IT'),('Non IT','Non IT'),('OTHER','OTHER')))
    added_date=models.DateTimeField(auto_now=True)
    active=models.BooleanField(default=True)
    def __str__(self):
        return self.name
