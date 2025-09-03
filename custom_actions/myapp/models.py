from django.db import models

class Course(models.Model):
    coursename=models.CharField(max_length=50)
    courseid=models.CharField(max_length=50,null=True)
    
    
    
    def __str__(self):
        return self.coursename

class Student(models.Model):
    stuname=models.CharField(max_length=50)
    sturoll=models.IntegerField(null=True)
    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    
    
    def __str__(self):
        return self.stuname
    

