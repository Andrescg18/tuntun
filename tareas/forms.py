from django import forms
from .models import Actividad

class CrearForm(forms.ModelForm):
    class Meta:
        model = Actividad
        fields = ['Titulo', 'descripcion', 'importante']
        widgets = {
            'Titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Write a titulo'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write a descripcion'}),
            'importante': forms.CheckboxInput(attrs={'class': 'form-check-input m-auto'}),
        }