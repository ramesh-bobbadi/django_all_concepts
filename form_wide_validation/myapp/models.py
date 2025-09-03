from django.db import models

class SearchRooms(models.Model):
    rent=models.IntegerField()
    rooms_count=models.IntegerField()
    water_fesility=models.CharField()
    
