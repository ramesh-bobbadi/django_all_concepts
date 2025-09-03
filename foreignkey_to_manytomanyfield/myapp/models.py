from django.db import models

class Student(models.Model):
    stuname=models.CharField(max_length=30)
    
    def __str__(self):
        return self.stuname
    
class Suplementry(models.Model):
    subject=models.CharField(max_length=50)
    student=models.ManyToManyField(Student, through="Apply")
    
    def __str__(self):
        return self.subject
    
class Apply(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    suplementry=models.ForeignKey(Suplementry,on_delete=models.CASCADE)
    money=models.IntegerField()
    date=models.DateField()
    
    def __str__(self):
        return f"{self.student - self.suplementry}"