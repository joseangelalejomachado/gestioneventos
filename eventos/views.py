from django.shortcuts import render, redirect
from .models import *
from .forms import ContactoForm, EventoForm
from django.contrib import messages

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
    if request.method == "POST":
        formulario = EventoForm(request.POST) # Para POST, formulario con datos
        
        # Métodos recomendado para validar el formulario y obtener los datos is_valid() y cleaned_data
        if formulario.is_valid():
            formulario.save()
            
            messages.success(request, "Evento creado correctamente")
            
            return redirect("listaeventos")
    else:
        formulario = EventoForm() # Para GET, formulario vacío
    
    return render(request, 'eventos/nuevo_evento.html', {'formulario': formulario})    
    
    # mensaje = ""
    # # Si el método es POST, significa que se ha enviado el formulario
    # if request.method == "POST":
        # nombre = request.POST.get("nombre", "")
        # direccion = request.POST.get("direccion", "")
        # aforo = request.POST.get("aforo", "")
        # # Para comprobar en terminal
        # print(f"\b--------\bNombre: {nombre}, Dirección: {direccion}, Aforo: {aforo}\b--------\b")
        
        
        # evento = Evento(nombre=nombre, direccion=direccion, aforo=aforo)
        # evento.save()
        # # Volvemos a página principal donde mostraremos un mensaje
        # mensaje = f"Evento '{nombre}' creado correctamente."
        # request.session["mensaje"] = mensaje
        # return redirect("listaeventos")

    # return render(request, 'eventos/nuevo_evento.html', {'mensaje': mensaje})
    
def contacto(request):
    if request.method == "POST":
        formulario = ContactoForm(request.POST)
        
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Evento creado correctamente")
            return redirect("listaeventos")
    else:
        formulario = ContactoForm()
        
    return render(request, 'eventos/contacto.html', {'formulario': formulario})