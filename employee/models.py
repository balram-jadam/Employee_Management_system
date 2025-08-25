from django.db import models

# Create your models here.

class EmployeeModel(models.Model):
    id = models.IntegerField(primary_key=True)
    name=models.CharField(max_length=50)
    age= models.IntegerField()
    city= models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10,decimal_places=2)
