from django.db import models

class Student(models.Model):
    stuname=models.CharField(max_length=255)
    course=models.CharField(max_length=255)
    stuid=models.IntegerField()
    
    
class Stumarks(models.Model):
    stusub=models.CharField(max_length=255)
    stumarks=models.CharField(max_length=255)
    stuid=models.IntegerField()
    