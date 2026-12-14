from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

# Create your model
class alumno(models.Model):
    rut = models.CharField(max_length=12, unique=True)
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    carrera = models.CharField(max_length=100)
    class Meta:
        verbose_name = 'Alumno'
        verbose_name_plural = 'Alumnos'
        ordering = ['nombres']

    def __str__(self):
        return self.nombres

class AsignaturaSemestre(models.Model):
    codigo = models.CharField(max_length=10)
    nombre = models.CharField(max_length=100)
    semestre = models.CharField(max_length=6)
    nota_final = models.DecimalField(max_digits=2, decimal_places=1, validators=[MinValueValidator(4.0), MaxValueValidator(7.0)])
    alumno_id = models.ForeignKey(alumno, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'AsignaturaSemestre'
        verbose_name_plural = 'AsignaturaSemestre'
        ordering = ['nombre']
    def __str__(self):
        return self.nombre


