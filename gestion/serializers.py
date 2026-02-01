from rest_framework import serializers
from .models import Estudiante, Curso


class EstudianteSerializer(serializers.ModelSerializer):
    nombre_curso = serializers.CharField(source="curso.nombre", read_only=True)

    class Meta:
        model = Estudiante
        fields = [
            "id",
            "nombre",
            "apellido",
            "dni",
            "email",
            "curso",
            "nombre_curso",
            "foto",
        ]


class CursoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Curso
        fields = ["id", "nombre", "codigo", "descripcion", "fecha_inicio"]
