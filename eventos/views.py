from django.shortcuts import render
from .models import *

# Create your views here.

def listaeventos(request): 
    eventos = Evento.objects.all().order_by('nombre')
    context = {'eventos': eventos}
    
    # Dentro de esta vista capturamos el evento de Filtro de lista_eventos.html
    nombre = request.GET.get("nombre", "")
    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)
    else:
        eventos = Evento.objects.all().order_by('nombre')
        
    context = {'eventos': eventos, 'nombre': nombre}
    return render(request, 'eventos/lista_eventos.html', context)