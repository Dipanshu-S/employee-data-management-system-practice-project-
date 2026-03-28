from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    Employee_id = models.CharField(max_length=10, unique=True)
    salary = models.FloatField()
    address = models.CharField()
    department = models.CharField(max_length=50)

    def __str__(self):
        return self.name