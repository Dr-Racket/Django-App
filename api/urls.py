from django.urls import path
from . import views
urlpatterns = [
    #Profes
    path('getTeachers/', views.getTeachers),
    path('postTeacher/', views.postTeacher),
    #Curso
    path('getCourses/', views.getCourses),
    path('postCourse/', views.postCourse),
    path('putCourse/', views.putCourse),
    #Semestre
    path('getSemester/', views.getSemester),
    path('postSemester/', views.postSemester),

    #Rutas para eliminar
    path('deleteCourse/<int:pk>/', views.deleteCourse),
    path('deleteTeacher/<int:pk>/', views.deleteTeacher),

    #Rutas para el algoritmo
    path('postAlgorithm/', views.postAlgorithm),
    path('deleteAlgorithm/', views.deleteAlgorithm),
]
