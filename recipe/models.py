
from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Receipe(models.Model):
    
    receipe_image = models.ImageField(upload_to="receipe_image/")
    receipe_name = models.CharField(max_length=100)
    receipe_category=models.CharField(max_length=100)
    receipe_description = models.TextField()
    receipe_process=models.TextField()
    receipe_ingredients = models.TextField()