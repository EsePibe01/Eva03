from django import forms
from django.core.exceptions import ValidationError
from .models import Reservacion

class Form_Reservacion(forms.ModelForm):
    class Meta:
        model = Reservacion
        fields = ['rut_del_reservante']
        widgets = {
            'rut_del_reservante': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '12345678-9'
            })
        }
        labels = {'rut_del_reservante': 'Ingresa tu RUT para confirmar'}

    def clean_rut_del_reservante(self):
        rut = self.cleaned_data.get('rut_del_reservante')

        rut = rut.replace('.', '')

        if '-' not in rut:
            raise ValidationError("El RUT debe incluir guion. Ej: 11111111-1")

        partes = rut.split('-')

        if len(partes) != 2:
            raise ValidationError("Formato de RUT inválido.")

        cuerpo, dv = partes

        if not cuerpo.isdigit():
            raise ValidationError("La parte antes del '-' debe ser numérica.")

        if not dv.isdigit() and dv.upper() != 'K':
            raise ValidationError("El dígito verificador debe ser número o K.")

        if len(cuerpo) < 7:
            raise ValidationError("El RUT es demasiado corto.")

        if len(dv) > 1:
            raise ValidationError("El dígito verificador debe ser solo uno.")

        return rut
