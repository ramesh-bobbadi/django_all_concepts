from django.db import models

class Student(models.Model):
    name=models.CharField(max_length=50)
    class role(models.TextChoices):
        staffuser='staffuser','StaffUser'
        superuser='superuser','SuperUser'
    type_user=models.CharField(choices=role.choices,max_length=50)
    
    def __str__(self):
        return f"{self.name} - {self.type_user}"
