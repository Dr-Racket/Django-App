from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Course, Teacher, Section

class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'
