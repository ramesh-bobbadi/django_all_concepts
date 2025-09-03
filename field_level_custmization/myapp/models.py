from django.db import models

class StudentInfo(models.Model):
    stuname=models.CharField(max_length=50,help_text="This is studentname")
    stuid=models.IntegerField()
    stubranch=models.CharField(max_length=30)
    
