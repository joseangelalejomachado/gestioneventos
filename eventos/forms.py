from django import forms

class EventoForm(forms.Form):
    nombre = forms.CharField(max_length=200, label="Nombre: ", required=True)
    direccion = forms.CharField(max_length=100, label='Dirección: ')
    aforo = forms.IntegerField(min_value=0, max_value=500, label='Aforo: ')