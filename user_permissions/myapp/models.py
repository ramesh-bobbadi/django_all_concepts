from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=50)
    classname=models.CharField(max_length=50)
    roll=models.IntegerField()
    
    def __str__(self):
        return f"{self.name} - {self.classname}"

