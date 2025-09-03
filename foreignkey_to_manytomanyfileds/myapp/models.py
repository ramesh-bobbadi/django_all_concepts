from django.db import models

class Student(models.Model):
    stuname=models.CharField(max_length=50)
    
    def __str__(self):
        return self.stuname

class Suplementary(models.Model):
    subject=models.CharField(max_length=50)
    student=models.ManyToManyField(Student,through='Apply')
    
    def __str__(self):
        return self.subject

class Apply(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    suplementary=models.ForeignKey(Suplementary,on_delete=models.CASCADE)
    examfee=models.IntegerField()
    date=models.DateField()
    
    
