from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.decorators import api_view, permission_classes
from rest_framework import status
from .models import Course, Teacher, Semester
from .serializers import CourseSerializer, TeacherSerializer, SemesterSerializer
# Create your views here.

@api_view(['GET'])
def getCourses(req):
    cursos = Course.objects.all()
    serializer = CourseSerializer(cursos,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def postCourse(req):
    data = req.data
    serializer = CourseSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def getTeachers(req):
    query = Teacher.objects.all()
    serializer = TeacherSerializer(query, many=True)
    return Response(serializer.data)

@api_view(['DELETE'])
@permission_classes([AllowAny])
def deleteTeacher(request,pk):
    teacher = Teacher.objects.get(id=pk)
    teacher.delete()
    return Response('')


@api_view(['DELETE'])
@permission_classes([AllowAny])
def deleteCourse(request, pk):
    try:
        # Busca el curso por su clave primaria (id)
        course = Course.objects.get(id=pk)
    except Course.DoesNotExist:
        return Response('El curso no existe', status=status.HTTP_404_NOT_FOUND)

    # Elimina el curso
    course.delete()
    return Response('Curso eliminado', status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
@permission_classes([AllowAny])
def putCourse(request):
    data = request.data
    course = Course.objects.filter(name = data["name"]).first()
    serializer = CourseSerializer(instance=course, data=data)
    if serializer.is_valid():
        serializer.save()
    else:
        return Response(serializer.errors, status=status.HTTP_401_UNAUTHORIZED)
    return Response(serializer.data)


@api_view(['POST'])
def postTeacher(request):
    data = request.data
    serializer = TeacherSerializer(data=request.data)
    if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def postSemester(req):
    data = req.data
    serializer = SemesterSerializer(data=req.data)
    if serializer.is_valid():
          serializer.save()
          return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def getSemester(req):
    query = Semester.objects.all()
    serializer = SemesterSerializer(query, many=True)
    return Response(serializer.data)


@api_view(['PUT'])
def modifyCourse(req):
    if req.method == 'PUT':
        data = req.data
        newname = data.get('new_name')
        oldname = data.get('old_name')

        try:
            curso = Course.objects.get(name=oldname)
            curso.name = newname
            curso.save()
            serializer = CourseSerializer(curso)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Course.DoesNotExist:
            return Response('El curso no existe', status=status.HTTP_404_NOT_FOUND)
    
    return Response('Método no permitido', status=status.HTTP_405_METHOD_NOT_ALLOWED)
