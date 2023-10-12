from django.urls import path
from . import views
urlpatterns = [
    path('getTeachers/', views.getTeachers),
    path('postTeacher/', views.postTeacher),
    path('getCourses/', views.getCourses),
    path('deleteCourse/<int:pk>/', views.deleteCourse),
    path('postCourse/', views.postCourse),
    path('putCourse/', views.putCourse),
    path('getSemester/', views.getSemester),
    path('postSemester/', views.postSemester),
    path('deleteTeacher/<int:pk>/', views.deleteTeacher),
    path('modifyCourse/', views.modifyCourse),
]
