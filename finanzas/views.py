from rest_framework import viewsets
from .serializers import PagoSerializer
from django.shortcuts import render, redirect
from django.contrib import messages
from rest_framework.pagination import PageNumberPagination
from .forms import MatriculaForm
from .models import Pago


class PaginationGrande(PageNumberPagination):
    page_size = 50
    page_size_query_param = "size"
    max_page_size = 100


class PagoViewSet(viewsets.ModelViewSet):
    pagination_class = PaginationGrande
    queryset = Pago.objects.all().order_by("-fecha_pago")
    serializer_class = PagoSerializer


def registrar_matricula(request):
    if request.method == "POST":
        form = MatriculaForm(request.POST)
        if form.is_valid():
            pago = form.save(commit=False)

            pago.tipo = "MATRICULA"
            pago.estado = "PAGADO"

            pago.save()

            messages.success(request, "Matrícula registrada con éxito.")
            return redirect("admin:index")
    else:
        form = MatriculaForm()

    return render(request, "finanzas/registrar_matricula.html", {"form": form})
