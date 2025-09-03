from django.db import models

# Create your models here.

class DataCard(models.Model):
    student_name=models.CharField(max_length=50)
    student_marks=models.IntegerField()
    student_branch=models.CharField(max_length=50,choices={('cse','CSE'),('aiml','AIML')})
    
    def __str__(self):
        return f"{self.student_name} - {self.student_branch}"
    

