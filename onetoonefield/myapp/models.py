from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=50)
    branch=models.CharField(max_length=10 ,choices=[('CSE','CSE'),('ECE','ECE'),('EEE','EEE')])
    
    def __str__(self):
        return f"{self.name} - {self.branch}"
    
class LoginId(models.Model):
    name=models.OneToOneField(Student,on_delete=models.CASCADE)
    loginid=models.IntegerField()
    
    def __str__(self):
        return f"{self.loginid}"

    
    
