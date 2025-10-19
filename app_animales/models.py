# app_animales/models.py
from django.db import models

class Animal(models.Model):
    nombre = models.CharField(max_length=100)
    raza = models.CharField(max_length=50, blank=True, null=True) 
    sexo = models.CharField(
        max_length=1, 
        choices=[
            ('M', 'Macho'), 
            ('H', 'Hembra'),
            ('I', 'Indeterminado') 
        ],
        default='I'
    )
    fecha_nacimiento = models.DateField(blank=True, null=True) 
    estado_actual = models.CharField(max_length=50, default='Disponible') 

    # 📌 Esta es la sección clave para corregir el nombre en el Admin
    class Meta:
        # Esto establece el nombre plural en el índice del panel de administración
        verbose_name_plural = "Animales"
        # Esto establece el nombre singular, que se usa en títulos y botones
        verbose_name = "Animal"

    def __str__(self):
        return f'Animal: {self.nombre} (Raza: {self.raza or "N/A"})'