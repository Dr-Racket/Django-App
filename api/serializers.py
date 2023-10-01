from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Course, Teacher, Section

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = '__all__'

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class SectionSerializer(serializers.ModelSerializer):
    
     class Meta:
        model = Course
        fields = '__all__'
