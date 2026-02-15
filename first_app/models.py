from django.db import models

# Create your models here.
class Course(models.Model):
    title = models.CharField(max_length=200)
    
    def __str__(self):
        return self.title

class Department(models.Model):
    name = models.CharField(max_length=200)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    age = models.IntegerField()
    course = models.ManyToManyField(Course)
    photo = models.ImageField(upload_to='media/', blank=True, null=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, blank=True, null=True, default=None)

    def __str__(self):
        return self.name
    