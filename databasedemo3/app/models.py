from django.db import models

class Employee(models.Model):
    empname=models.CharField(max_length=255)
    empnumber=models.IntegerField()
    empsal=models.IntegerField()
    emploc=models.CharField(max_length=255)
    empdept=models.IntegerField()
    
class Condidate(models.Model):
    conname=models.CharField(max_length=100)
    conage=models.IntegerField()
    conloc=models.CharField(max_length=100)
    consal=models.IntegerField()
    condept=models.IntegerField()
    conph=models.IntegerField(null=True)
    

