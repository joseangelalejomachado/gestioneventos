from django.shortcuts import render, redirect

from .models import Evento

# Create your views here.

def listaeventos(request):
    eventos = Evento.objects.all().order_by('nombre')

    # Dentro de esta vista capturamos el evento de Filtro de lista_eventos.html
    nombre = request.GET.get("nombre", "")
    if nombre:
        eventos = eventos.filter(nombre__icontains=nombre)

    # El valor del filtro no va en el contexto: la plantilla lo lee de request.GET
    mensaje = request.session.pop("mensaje", "")
    context = {
        "eventos": eventos,
        "mensaje": mensaje,
    }
    return render(request, "eventos/lista_eventos.html", context)

def nuevoevento(request):
    # Si el método es POST, significa que se ha enviado el formulario
    if request.method == "POST":
        nombre = request.POST.get("nombre", "")
        direccion = request.POST.get("direccion", "")
        aforo = request.POST.get("aforo", "")

        evento = Evento(nombre=nombre, direccion=direccion, aforo=aforo)
        evento.save()
        # Volvemos a página principal donde mostraremos un mensaje
        request.session["mensaje"] = f"Evento '{nombre}' creado correctamente."
        return redirect("listaeventos")

    return render(request, "eventos/nuevo_evento.html")
