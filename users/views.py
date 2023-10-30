from rest_framework import serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.contrib.auth.hashers import make_password
from rest_framework import status

from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import User, TempStorage
from .serializers import UserSerializer, UserSerializerToken


class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)
        token['username'] = user.username
        token['isAdmin'] = user.is_staff  # Incluye la información de si es administrador o no
        return token


class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])  # Agrega esta decoración para requerir autenticación
def get_user_info(request):
    """Obtener información del usuario actual, incluyendo si es administrador."""
    user = request.user
    user_data = {
        'id': user.id,
        'username': user.username,
        'email': user.email,
        'isAdmin': user.is_staff  # Incluye la información de si es administrador
    }

    print(user)
    print(user_data)
    return Response(user_data)


@api_view(['GET'])
def get_routes(request):
    """Devuelve una vista que contiene todas las rutas posibles."""
    routes = [
        '/api/token',
        '/api/token/refresh'
    ]
    return Response(routes)

