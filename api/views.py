from rest_framework import viewsets
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .serializer import ProgrammerSerializer
from .models import programmer, Clase, Estudiante
from .forms import ProgrammerForm, ClaseForm, EstudianteForm


# ---------- API REST (Django REST Framework) ----------

class ProgrammerViewSet(viewsets.ModelViewSet):
    queryset = programmer.objects.all()
    serializer_class = ProgrammerSerializer


# ---------- Vista de estudiantes en /api/ con el estilo del sitio ----------

def estudiantes_api_view(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'api_estudiantes.html', {'estudiantes': estudiantes})


# ---------- Vistas de páginas (templates del sitio) ----------

def home(request):
    return render(request, 'home.html')


def quienes_somos(request):
    return render(request, 'quienes_somos.html')


def servicios(request):
    return render(request, 'servicios.html')


def contacto(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        email = request.POST.get('email')
        asunto = request.POST.get('asunto')
        mensaje = request.POST.get('mensaje')
        messages.success(request, f'Gracias {nombre}, tu mensaje fue enviado correctamente.')
        return redirect('contacto')
    return render(request, 'contacto.html')


# ---------- Panel de administración personalizado ----------

def panel_home(request):
    return render(request, 'panel/home.html')


# ----- CRUD Programmer -----

def programmer_list(request):
    programadores = programmer.objects.all()
    return render(request, 'panel/programmer_list.html', {'programadores': programadores})


def programmer_create(request):
    if request.method == 'POST':
        form = ProgrammerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Programador creado correctamente.')
            return redirect('programmer_list')
    else:
        form = ProgrammerForm()
    return render(request, 'panel/programmer_form.html', {'form': form, 'titulo': 'Nuevo Programador'})


def programmer_update(request, pk):
    obj = get_object_or_404(programmer, pk=pk)
    if request.method == 'POST':
        form = ProgrammerForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Programador actualizado correctamente.')
            return redirect('programmer_list')
    else:
        form = ProgrammerForm(instance=obj)
    return render(request, 'panel/programmer_form.html', {'form': form, 'titulo': 'Editar Programador'})


def programmer_delete(request, pk):
    obj = get_object_or_404(programmer, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Programador eliminado correctamente.')
        return redirect('programmer_list')
    return render(request, 'panel/programmer_confirm_delete.html', {'objeto': obj})


# ----- CRUD Clase -----

def clase_list(request):
    clases = Clase.objects.all()
    return render(request, 'panel/clase_list.html', {'clases': clases})


def clase_create(request):
    if request.method == 'POST':
        form = ClaseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Clase creada correctamente.')
            return redirect('clase_list')
    else:
        form = ClaseForm()
    return render(request, 'panel/clase_form.html', {'form': form, 'titulo': 'Nueva Clase'})


def clase_update(request, pk):
    obj = get_object_or_404(Clase, pk=pk)
    if request.method == 'POST':
        form = ClaseForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Clase actualizada correctamente.')
            return redirect('clase_list')
    else:
        form = ClaseForm(instance=obj)
    return render(request, 'panel/clase_form.html', {'form': form, 'titulo': 'Editar Clase'})


def clase_delete(request, pk):
    obj = get_object_or_404(Clase, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Clase eliminada correctamente.')
        return redirect('clase_list')
    return render(request, 'panel/clase_confirm_delete.html', {'objeto': obj})


# ----- CRUD Estudiante -----

def estudiante_list(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'panel/estudiante_list.html', {'estudiantes': estudiantes})


def estudiante_create(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante creado correctamente.')
            return redirect('estudiante_list')
    else:
        form = EstudianteForm()
    return render(request, 'panel/estudiante_form.html', {'form': form, 'titulo': 'Nuevo Estudiante'})


def estudiante_update(request, pk):
    obj = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        form = EstudianteForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'Estudiante actualizado correctamente.')
            return redirect('estudiante_list')
    else:
        form = EstudianteForm(instance=obj)
    return render(request, 'panel/estudiante_form.html', {'form': form, 'titulo': 'Editar Estudiante'})


def estudiante_delete(request, pk):
    obj = get_object_or_404(Estudiante, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'Estudiante eliminado correctamente.')
        return redirect('estudiante_list')
    return render(request, 'panel/estudiante_confirm_delete.html', {'objeto': obj})