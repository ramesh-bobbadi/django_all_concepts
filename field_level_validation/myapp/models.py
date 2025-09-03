from django.db import models

class EligibleCondidate(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    marks=models.IntegerField()
    eligible=models.CharField(max_length=20)
    
