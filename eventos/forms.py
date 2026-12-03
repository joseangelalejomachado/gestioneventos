from django import forms
from django.utils.html import format_html

class EventoForm(forms.Form):
    nombre = forms.CharField(max_length=200, label="Nombre: ", required=True)
    direccion = forms.CharField(max_length=100, label='Dirección: ')
    aforo = forms.IntegerField(
            min_value=0,
            max_value=500,
            label="Aforo: ",
            help_text=format_html( #Format_html no requerido, cosa vista por cuenta propia.
                '<span style="color: gray;">{}</span>',
                "Aforo máximo permitido en EL EVENTO",
            ),
    )
    
    # Datos no existentes en la base de dato, para hacer pruebas - ABAJO
    email = forms.EmailField(min_length=15, required=True,help_text="Solo se admite @gmail.com y @hotmail.com", error_messages= {
        "required": "Este campo es obligatorio",
        "min_length": "El campo debe contener al menos 15 carácteres contando el @",
    },
    label="Correo electrónico",      
    )
    
    def clean_aforo(self):
        aforo = self.cleaned_data["aforo"]
    
        if aforo < 50:
            raise forms.ValidationError(
                "El aforo mínimo permitido es de 50 personas."
            )
        return aforo