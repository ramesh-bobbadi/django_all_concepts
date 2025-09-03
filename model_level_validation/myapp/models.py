from django.db import models
from django.core.exceptions import ValidationError

class DeveloperSkills(models.Model):
    devname=models.CharField(max_length=50)
    rollname=models.CharField(max_length=50)
    nolanguage=models.IntegerField()
    expect_salary=models.IntegerField()
    
    def clean(self):
       if not self.expect_salary <50000:
         raise ValidationError("expect_salary must below the 50000k")
     
    
