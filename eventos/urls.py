from django.urls import path

from . import views

urlpatterns = [
    path("", views.listaeventos, name="listaeventos"),
    path("eventos/nuevo", views.nuevoevento, name="nuevoevento"),
    path("eventos/detalle/<int:pk>", views.detalleevento, name="detalleevento"),
    path("eventos/editar/<int:pk>", views.editarevento, name="editarevento"),
    path("eventos/eliminar/<int:pk>", views.eliminarevento, name="eliminarevento"),
    path("contacto", views.contacto, name="contacto"),
]