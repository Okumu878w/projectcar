from django.db import models

# Create your models here.
class car(models.Model):
    name=models.CharField(max_length=50)
    description=models.CharField(max_length=200)
    year=models.IntegerField()
    brand=models.CharField(max_length=30)