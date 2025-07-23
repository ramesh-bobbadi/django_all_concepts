from django.db import models

class Product(models.Model):
    productname=models.CharField(max_length=100)
    productinfo=models.CharField(max_length=200)
    productimg=models.ImageField()
    productprice=models.IntegerField()
    
class Userinfo(models.Model):
    username=models.CharField(max_length=50)
    userid=models.IntegerField()
    userloc=models.CharField(max_length=50)