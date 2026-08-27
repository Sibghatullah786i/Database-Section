from django.db import models

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=200)
    age=models.PositiveIntegerField()
    city=models.CharField(max_length=200)
    total_marks= models.PositiveIntegerField()
    obt_marks= models.PositiveIntegerField()
    email= models.EmailField(max_length=200,unique=True)
    
    def __str__(self):
        return self.name
    
class Teacher(models.Model):
    name= models.CharField(max_length=200)
    age= models.PositiveIntegerField()
    city= models.CharField(max_length=200)
    department= models.CharField(max_length=290)
    
    def __str__(self):
        return self.name
