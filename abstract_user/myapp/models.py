from django.db import models
from django.contrib.auth.models import AbstractUser

class Student(models.Model):
    name=models.CharField(max_length=50)
    type_user=models.CharField(max_length=50,choices=[('staff','st_aff'),('superuser','superuser')])
        
    def __str__(self):
        return f"{self.name} - {self.type_user}"
    
class CustomUser(AbstractUser):
    mobile_ph=models.IntegerField(null=True)
    mail=models.EmailField(null=True)
    