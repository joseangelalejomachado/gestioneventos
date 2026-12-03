from django.shortcuts import render, redirect
from .models import *
from .models import EventoForm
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
        
    mensaje = request.session.pop("mensaje", "")
    context = {
        "eventos": eventos,
        "nombre": nombre,
        "mensaje": mensaje,
    }
    return render(request, "eventos/lista_eventos.html", context)

def nuevoevento(request):
    mensaje = ""
    # Si el método es POST, significa que se ha enviado el formulario
    if request.method == "POST":
        nombre = request.POST.get("nombre", "")
        direccion = request.POST.get("direccion", "")
        aforo = request.POST.get("aforo", "")
        # Para comprobar en terminal
        print(f"\b--------\bNombre: {nombre}, Dirección: {direccion}, Aforo: {aforo}\b--------\b")
        
        
        evento = Evento(nombre=nombre, direccion=direccion, aforo=aforo)
        evento.save()
        # Volvemos a página principal donde mostraremos un mensaje
        mensaje = f"Evento '{nombre}' creado correctamente."
        request.session["mensaje"] = mensaje
        return redirect("listaeventos")

    return render(request, 'eventos/nuevo_evento.html', {'mensaje': mensaje})