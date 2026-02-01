from django import forms
from django.core.exceptions import ValidationError
from .models import Pago


class MatriculaForm(forms.ModelForm):
    class Meta:
        model = Pago
        fields = ["estudiante", "monto", "concepto"]

    def clean(self):
        cleaned_data = super().clean()
        estudiante = cleaned_data.get("estudiante")

        existe_matricula = Pago.objects.filter(
            estudiante=estudiante, tipo="MATRICULA", estado="PAGADO"
        ).exists()

        if existe_matricula:
            raise ValidationError(
                f"El estudiante {estudiante.nombre} ya tiene una matrícula pagada."
            )
        return cleaned_data
