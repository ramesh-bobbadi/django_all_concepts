from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Review(models.Model):
    book_title = models.CharField(max_length=200)
    author_name = models.CharField(max_length=100)
    review_text = models.TextField()
    book_img=models.ImageField()