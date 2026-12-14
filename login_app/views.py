from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

@api_view(['POST'])
@permission_classes((AllowAny,))
def login(request):
    usuario = request.data.get('username')
    password = request.data.get('password')

    if not usuario or not password:
        return Response(
            {'error': 'Se requiere usuario y contraseña'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    user = authenticate(username=usuario, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'usuario': user.username,
            'user_id': user.id
        }, status=status.HTTP_201_CREATED)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    request.user.auth_token.delete()
    return Response({
        'message': 'Usuario ha cerrado sesión correctamente'
    }, status=status.HTTP_202_ACCEPTED)