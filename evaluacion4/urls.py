"""
URL configuration for evaluacion4 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from alumnos_app.views import *
from login_app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('alumno/crear', crear_alumno),
    path('alumnos', listar_alumnos),
    path('alumno/modificar/<int:id>', modificar_alumno),
    path('alumno/eliminar/<int:id>', eliminar_alumno),
    path('AsignaturaSemestre/crear', crear_AsignaturaSemestre),
    path('AsignaturasSemestre', listar_AsignaturasSemestre),
    path('AsignaturaSemestre/modificar/<int:id>', modificar_AsignaturaSemestre),
    path('AsignaturaSemestre/eliminar/<int:id>', eliminar_AsignaturaSemestre),
    path('login', login),
    path('logout', logout),
]