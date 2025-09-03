from django.db import models

class Student(models.Model):
    stuname=models.CharField(max_length=30)

    
    def __str__(self):
        return f"{self.stuname}"

class Course(models.Model):
    coursename=models.CharField(max_length=30)
    student=models.ManyToManyField(Student)
    
    def __str__(self):
        return f"{self.coursename}"
    