from django.urls import path
from . import views

urlpatterns = [
    path("registrar-matricula/", views.registrar_matricula, name="registrar_matricula"),
]
