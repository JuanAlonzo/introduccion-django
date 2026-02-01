import uuid
from django.db import models
from gestion.models import Estudiante


class Pago(models.Model):
    TIPO_PAGO_CHOICES = [
        ("MATRICULA", "Matrícula"),
        ("MENSUALIDAD", "Mensualidad"),
        ("EXTRA", "Examen Extra"),
    ]

    ESTADO_CHOICES = [
        ("PENDIENTE", "Pendiente"),
        ("PAGADO", "Pagado"),
        ("VENCIDO", "Vencido"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # Usamos ForeignKey apuntando a Estudiante (que ahora usa UUID).
    # related_name='pagos' nos permite hacer estudiante.pagos.all()
    estudiante = models.ForeignKey(
        Estudiante, on_delete=models.PROTECT, related_name="pagos"
    )
    tipo = models.CharField(max_length=11, choices=TIPO_PAGO_CHOICES)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_pago = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=9, choices=ESTADO_CHOICES, default="PENDIENTE")
    concepto = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.estudiante.apellido} (${self.monto} | {self.estado})"
