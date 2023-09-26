from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.serializer import Serializer

from .models import Curso
from .serializers import CursoSerializer
# Create your views here.

@api_view(['GET'])
def getCursos(req):
    cursos = Curso.objects.all()
    serializer = CursoSerializer(cursos,many=True)
    return Response(serializer.data)

