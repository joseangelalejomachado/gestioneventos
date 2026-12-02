from django.shortcuts import render

# Create your views here.

def listaeventos(request):
    eventos = Evento.objects.all().order_by('nombre')
    context = {'eventos': eventos}
    return render(request, 'eventos/lista_eventos.html', {})