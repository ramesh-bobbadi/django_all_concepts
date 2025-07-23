from django.db import models

# Create your models here.
class Employee(models.Model):
    empname=models.CharField(max_length=50)
    empvalue=models.IntegerField()
    dept=models.IntegerField()
    emploc=models.CharField(max_length=100)
   
    
class Manager(models.Model):
    managername=models.CharField(max_length=50)
    dept=models.IntegerField()
    managerid=models.IntegerField()
    managerloc=models.CharField(max_length=100)