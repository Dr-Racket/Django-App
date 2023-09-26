from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Course(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=60)
    year = models.DateField()
    catedras = models.IntegerField()
    ayudantias = models.IntegerField()

class Teacher(models.Model):
    name = models.CharField(max_length=255)


class Section(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)