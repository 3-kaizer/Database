from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10 ,default="unkown")
    email = models.EmailField(unique=True)
    

    def __str__(self):
        return self.name

  



