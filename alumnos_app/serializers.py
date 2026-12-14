from rest_framework import serializers
from alumnos_app.models import alumno, AsignaturaSemestre

class alumnoSerializer(serializers.ModelSerializer):
    class Meta:
        model = alumno
        fields = '__all__'

class AsignaturaSemestreSerializer(serializers.ModelSerializer):
    class Meta:
        model = AsignaturaSemestre
        fields = '__all__'