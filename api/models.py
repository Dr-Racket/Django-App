from django.db import models
from django.contrib.auth.models import AbstractUser
from sys import path

# Create your models here.

class Teacher(models.Model):
    name = models.CharField(max_length=255)
    type = models.CharField(max_length=255) #Tipo de profesor (academico, part time, adjunto)

# easteregg

class Semester(models.Model):
    year = models.IntegerField()
    number = models.IntegerField()


#Semestre en la carrera


class Course(models.Model):
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=60)
    semester = models.IntegerField() #1 to 2
    semesterincareer = models.IntegerField() #1 to 10
    catedras = models.IntegerField()
    ayudantias = models.IntegerField()


class Section(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)




