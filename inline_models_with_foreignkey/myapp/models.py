from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=50)
    rollno=models.IntegerField()
    branch=models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.name} - {self.rollno}"

class Marksheet(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    subject=models.CharField(max_length=100)
    marks=models.IntegerField()
    
    def __str__(self):
        return f"{self.subject} - {self.marks}"
    
class Attendance(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    date=models.DateField()
    status=models.CharField(max_length=10, choices=[('Present','Present'),('Absent','Abesent')])
    
    def __str__(self):
        return f"{self.date} - {self.status}"
    
    
    
