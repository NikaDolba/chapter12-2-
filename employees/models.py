from django.db import models

# Create your models here.
class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    jobtitle_name = models.CharField(max_length=100)
    salary = models.PositiveBigIntegerField(blank=False)