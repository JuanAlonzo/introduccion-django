from django import forms
from .models import Estudiante


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ["nombre", "apellido", "dni", "email", "curso", "foto"]
        labels = {
            "dni": "DNI (Documento Nacional de Identidad)",
            "curso": "Curso a Asignar",
        }
