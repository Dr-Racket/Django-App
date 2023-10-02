from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Course, Teacher, Section, Semester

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
        model = Section
        fields = '__all__'

class SemesterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Semester
        fields = "__all__"
        unique_together = ['number', 'year']
    def validate(self, data):
        if data['number'] not in [1,2]:
            raise serializers.ValidationError("Semester must be in [0,1]")
        return data
