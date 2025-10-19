# app_animales/views.py
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.urls import reverse

# Importamos el modelo y el formulario de nuestra aplicación
from .models import Animal # ANIMAL en lugar de Student
from .forms import AnimalForm # ANIMALFORM en lugar de StudentForm


# 1. Vista de listado (index)
def index(request):
    """Muestra la lista de todos los animales."""
    return render(request, 'app_animales/index.html', {
        # 'animals' en lugar de 'students'
        'animals': Animal.objects.all()
    })


# 2. Vista de detalle (se mantiene como un simple redireccionamiento)
# Aunque en la plantilla anterior usamos modales, es bueno mantener esta vista.
def view_animal(request, id): # view_animal en lugar de view_student
    return HttpResponseRedirect(reverse('index'))


# 3. Vista de Añadir (add)
def add(request):
    if request.method == 'POST':
        # Usamos AnimalForm y request.POST
        form = AnimalForm(request.POST) 
        if form.is_valid():
            # 📌 Adaptamos los nombres de los campos a los del modelo Animal
            new_nombre = form.cleaned_data['nombre']
            new_raza = form.cleaned_data['raza']
            new_sexo = form.cleaned_data['sexo']
            new_fecha_nacimiento = form.cleaned_data['fecha_nacimiento']
            new_estado_actual = form.cleaned_data['estado_actual']

            new_animal = Animal(
                nombre=new_nombre,
                raza=new_raza,
                sexo=new_sexo,
                fecha_nacimiento=new_fecha_nacimiento,
                estado_actual=new_estado_actual
            )
            new_animal.save()
            
            # Renderizamos la plantilla 'app_animales/add.html'
            return render(request, 'app_animales/add.html', {
                'form': AnimalForm(),
                'success': True
            })
    else:
        form = AnimalForm()
        
    return render(request, 'app_animales/add.html', {
        'form': AnimalForm()
    })


# 4. Vista de Edición (edit)
def edit(request, id):
    # Usamos get_object_or_404 para manejar errores si el ID no existe
    animal = get_object_or_404(Animal, pk=id)

    if request.method == 'POST':
        # Pasamos la instancia del animal para que el formulario se precargue
        form = AnimalForm(request.POST, instance=animal)
        if form.is_valid():
            form.save()
            # Renderizamos la plantilla 'app_animales/edit.html'
            return render(request, 'app_animales/edit.html', {
                'form': form,
                'success': True
            })
    else:
        # Preparamos el formulario con los datos existentes
        form = AnimalForm(instance=animal) 
        
    return render(request, 'app_animales/edit.html', {
        'form': form
    })


# 5. Vista de Eliminación (delete)
def delete(request, id):
    if request.method == 'POST':
        # Usamos get_object_or_404 para asegurar que el objeto existe antes de intentar eliminar
        animal = get_object_or_404(Animal, pk=id)
        animal.delete()
        
    # Redirigimos al listado principal (index)
    return HttpResponseRedirect(reverse('index'))