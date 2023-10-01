from django.urls import path
from . import views
urlpatterns = [
    path('getTeachers/', views.getTeachers),
    path('postTeacher/', views.postTeacher)
]