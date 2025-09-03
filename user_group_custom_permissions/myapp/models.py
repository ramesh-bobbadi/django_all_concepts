from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=50)
    user=models.CharField(max_length=50,choices={('staff','staff'),('superuser','superuser')})
    course=models.CharField(max_length=50,choices={('react','react'),('djnago','django'),('python','python')},null=True)
    partener=models.CharField(max_length=50,null=True)
    def __str__(self):
        return f"{self.name} - {self.user} - {self.partener}"
    
    

    
