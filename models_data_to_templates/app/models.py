from django.db import models

# Create your models here.
class Employee(models.Model):
    empname=models.CharField(max_length=100)
    empdept=models.IntegerField()
    empsal=models.IntegerField()
    emploc=models.CharField(100)