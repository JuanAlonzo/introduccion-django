from django.contrib import admin
from .models import Pago


class PagoAdmin(admin.ModelAdmin):
    list_display = ("estudiante", "tipo", "monto", "estado", "fecha_pago")
    list_filter = ("tipo", "estado", "fecha_pago")
    search_fields = ("estudiante__apellido", "estudiante__dni")


admin.site.register(Pago, PagoAdmin)
