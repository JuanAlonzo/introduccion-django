from rest_framework import viewsets, filters
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Sum
from django.utils import timezone
from .models import Estudiante
from .serializers import EstudianteSerializer
from rest_framework.pagination import PageNumberPagination
from finanzas.models import Pago


class PaginationGrande(PageNumberPagination):
    page_size = 50
    page_size_query_param = "size"
    max_page_size = 100


class EstudianteViewSet(viewsets.ModelViewSet):
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    filterset_fields = ["curso", "dni"]
    search_fields = ["nombre", "apellido", "email"]
    ordering_fields = ["apellido", "fecha_registro"]
    queryset = Estudiante.objects.all().order_by("-fecha_registro")
    serializer_class = EstudianteSerializer


@api_view(["GET"])
def api_dashboard(request):
    # Total de estudiantes
    total_estudiantes = Estudiante.objects.count()

    # Recaudación de hoy
    hoy = timezone.localtime(timezone.now()).date()
    recaudacion_hoy = (
        Pago.objects.filter(fecha_pago=hoy, estado="PAGADO").aggregate(
            total=Sum("monto")
        )["total"]
        or 0
    )

    matriculas_pagadas = Pago.objects.filter(tipo="MATRICULA", estado="PAGADO").count()

    falta_matricular = total_estudiantes - matriculas_pagadas

    data = {
        "total_estudiantes": total_estudiantes,
        "recaudacion_hoy": recaudacion_hoy,
        "falta_matricular": falta_matricular,
        "fecha_servidor": hoy,
    }
    return Response(data)
