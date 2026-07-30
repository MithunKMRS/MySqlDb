from django.db import models

# Create your models here.
class Student(models.Model):
    id=models.IntegerField(primary_key=True)
    stname=models.CharField(max_length=100)
    stage=models.CharField(max_length=100)