from django.urls import path, include
from rest_framework import routers
from . import views
from . import api
from finanzas.views import PagoViewSet

router = routers.DefaultRouter()
router.register(r"estudiantes", api.EstudianteViewSet)
router.register(r"pagos", PagoViewSet)

urlpatterns = [
    # Rutas HTML
    path("dashboard/", views.dashboard_director, name="dashboard"),
    path("estudiantes/", views.lista_estudiantes, name="lista_estudiantes"),
    path("estudiantes/crear/", views.crear_estudiante, name="crear_estudiante"),
    path(
        "estudiantes/editar/<uuid:id>/",
        views.actualizar_estudiante,
        name="actualizar_estudiante",
    ),
    path(
        "estudiantes/eliminar/<uuid:id>/",
        views.eliminar_estudiante,
        name="eliminar_estudiante",
    ),
    # Rutas API
    path("api/v1/", include(router.urls)),
    path("api/v1/dashboard/", api.api_dashboard, name="api_dashboard"),
]
