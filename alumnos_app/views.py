from django.shortcuts import render

# Create your views here.
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from alumnos_app.models import alumno, AsignaturaSemestre
from alumnos_app.serializers import alumnoSerializer, AsignaturaSemestreSerializer
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated



@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_alumno(request):
    datos_deserializado = alumnoSerializer(data=request.data)
    if datos_deserializado.is_valid():
        datos_deserializado.save()
        return Response(datos_deserializado.data, status=status.HTTP_201_CREATED)
    else:
        return Response(datos_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])

def listar_alumnos(request):
    alumnos = alumno.objects.all()
    serializer = alumnoSerializer(alumnos, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_alumno(request, id):
    try:
        alumno = alumno.objects.get(id=id)
        datos_deserializado = alumnoSerializer(alumno, data=request.data)
        if datos_deserializado.is_valid():
            datos_deserializado.save()
            return Response(datos_deserializado.data, status=status.HTTP_200_OK)
        else:
            return Response(datos_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)

    except alumno.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_alumno(request, id):
    try:
        alumno = alumno.objects.get(id=id)
        alumno.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)


@api_view(['POST', 'PUT'])
@permission_classes([IsAuthenticated])
def crear_AsignaturaSemestre(request):
    datos_deserializado = AsignaturaSemestreSerializer(data=request.data)
    if datos_deserializado.is_valid():
        datos_deserializado.save()
        return Response(datos_deserializado.data, status=status.HTTP_201_CREATED)
    else:
        return Response(datos_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])

def listar_AsignaturasSemestre(request):
    AsignaturasSemestre = AsignaturaSemestre.objects.all()
    serializer = AsignaturaSemestreSerializer(AsignaturasSemestre, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def modificar_AsignaturaSemestre(request, id):
    try:
        AsignaturaSemestre = AsignaturaSemestre.objects.get(id=id)
        datos_deserializado = AsignaturaSemestreSerializer(AsignaturaSemestre, data=request.data)
        if datos_deserializado.is_valid():
            datos_deserializado.save()
            return Response(datos_deserializado.data, status=status.HTTP_200_OK)
        else:
            return Response(datos_deserializado.errors, status=status.HTTP_400_BAD_REQUEST)

    except AsignaturaSemestre.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def eliminar_AsignaturaSemestre(request, id):
    try:
        AsignaturaSemestre = AsignaturaSemestre.objects.get(id=id)
        AsignaturaSemestre.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    except:
        return Response(status=status.HTTP_404_NOT_FOUND)
