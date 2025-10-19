from django import forms
from .models import Animal # ⬅️ Cambiado de Student a Animal


class AnimalForm(forms.ModelForm): # ⬅️ Cambiado de StudentForm a AnimalForm
    class Meta:
        model = Animal
        # ⬅️ Campos adaptados para el modelo Animal
        fields = ['nombre', 'raza', 'sexo', 'fecha_nacimiento', 'estado_actual'] 
        
        # ⬅️ Etiquetas (Labels) traducidas al español
        labels = {
            'nombre': 'Nombre',
            'raza': 'Raza',
            'sexo': 'Sexo',
            'fecha_nacimiento': 'Fecha de Nacimiento',
            'estado_actual': 'Estado Actual'
        }
        
        # ⬅️ Widgets adaptados, manteniendo las clases de Bootstrap
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'raza': forms.TextInput(attrs={'class': 'form-control'}),
            'sexo': forms.Select(attrs={'class': 'form-control'}), # Usamos Select para las opciones de sexo
            'fecha_nacimiento': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}), # Usamos DateInput con type=date para calendario
            'estado_actual': forms.TextInput(attrs={'class': 'form-control'}),
        }