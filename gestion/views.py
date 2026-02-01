from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Estudiante
from .forms import EstudianteForm
from finanzas.models import Pago


def es_admin(user):
    return user.is_superuser


@login_required
def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    context = {
        "estudiantes": estudiantes,
    }
    return render(request, "gestion/lista_estudiantes.html", context)


@login_required
def crear_estudiante(request):
    if request.method == "POST":
        form = EstudianteForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("lista_estudiantes")
    else:
        form = EstudianteForm()
    context = {
        "form": form,
    }
    return render(request, "gestion/crear_estudiante.html", context)


@login_required
def actualizar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, pk=id)
    if request.method == "POST":
        form = EstudianteForm(
            request.POST,
            instance=estudiante,
            files=request.FILES,
        )
        if form.is_valid():
            form.save()
            return redirect("lista_estudiantes")
    else:
        form = EstudianteForm(instance=estudiante)

    context = {
        "form": form,
    }
    return render(request, "gestion/crear_estudiante.html", context)


@login_required
@user_passes_test(es_admin)
def eliminar_estudiante(request, id):
    estudiante = get_object_or_404(Estudiante, pk=id)
    if request.method == "POST":
        # Confirmar eliminación si es POST
        estudiante.delete()
        return redirect("lista_estudiantes")
    # Caso si es GET, mostrar una confirmación
    return render(
        request, "gestion/eliminar_estudiante.html", {"estudiante": estudiante}
    )


@login_required
def dashboard_director(request):
    # Total de estudiantes
    total_estudiantes = Estudiante.objects.count()

    # Recaudación de hoy
    hoy = timezone.now().date()
    recaudacion_hoy = Pago.objects.filter(fecha_pago=hoy, estado="PAGADO").aggregate(
        total=Sum("monto")
    )["total"]

    if recaudacion_hoy is None:
        recaudacion_hoy = 0

    # Total de matrículas pagadas
    matriculas_pagadas = Pago.objects.filter(tipo="MATRICULA", estado="PAGADO").count()

    falta_matricular = total_estudiantes - matriculas_pagadas

    context = {
        "total_estudiantes": total_estudiantes,
        "recaudacion_hoy": recaudacion_hoy,
        "falta_matricular": falta_matricular,
        "fecha_servidor": hoy,
    }
    return render(request, "gestion/dashboard.html", context)
