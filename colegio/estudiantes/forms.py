from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'apellido', 'correo', 'edad']

    # Validación personalizada para la edad
    def clean_edad(self):
        edad = self.cleaned_data.get('edad')
        if edad < 5:
            raise forms.ValidationError("La edad mínima es de 5 años.")
        if edad > 100:
            raise forms.ValidationError("La edad máxima es de 100 años.")
        return edad
