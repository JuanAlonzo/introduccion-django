from rest_framework import serializers
from .models import Pago


class PagoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pago
        fields = "__all__"

    def validate(self, data):
        estudiante = data.get("estudiante")
        tipo = data.get("tipo")
        estado = data.get("estado")

        if tipo == "MATRICULA" and estado == "PAGADO":
            existe = Pago.objects.filter(
                estudiante=estudiante, tipo="MATRICULA", estado="PAGADO"
            ).exists()
            if existe:
                raise serializers.ValidationError(
                    f"El estudiante {estudiante} ya tiene una matrícula pagada."
                )
        return data
