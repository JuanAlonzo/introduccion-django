import uuid
from django.db import models


class Curso(models.Model):
    """
    Representa una materia o grado escolar (ej. 'Matemáticas I', 'Historia').
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100)
    codigo = models.CharField(
        max_length=10, unique=True, help_text="Identificador único, ej: MAT101"
    )
    descripcion = models.TextField(blank=True, null=True)
    fecha_inicio = models.DateField()

    def __str__(self):
        return f"{self.nombre} ({self.codigo})"


class Estudiante(models.Model):
    """
    Informacion personal de un estudiante y su curso asignado.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # on_delete=models.CASCADE: Si se elimina un curso, se eliminan sus estudiantes
    # related_name="estudiantes": Permite acceder a los estudiantes de un curso via curso.estudiantes.all()
    curso = models.ForeignKey(
        Curso, on_delete=models.CASCADE, related_name="estudiantes"
    )
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    dni = models.CharField(max_length=8, unique=True)
    fecha_registro = models.DateField(auto_now_add=True)

    foto = models.ImageField(upload_to="estudiantes/", blank=True, null=True)

    def __str__(self):
        return f"{self.apellido}, {self.nombre}"
