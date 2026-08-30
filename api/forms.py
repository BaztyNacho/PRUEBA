from django import forms
from .models import programmer, Clase, Estudiante


class ProgrammerForm(forms.ModelForm):
    class Meta:
        model = programmer
        fields = '__all__'
        widgets = {
            'fullname': forms.TextInput(attrs={'class': 'form-control'}),
            'nickname': forms.TextInput(attrs={'class': 'form-control'}),
            'language': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class ClaseForm(forms.ModelForm):
    class Meta:
        model = Clase
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
        }


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = '__all__'
        widgets = {
            'numero': forms.NumberInput(attrs={'class': 'form-control'}),
            'nombre_titular': forms.TextInput(attrs={'class': 'form-control'}),
            'salon': forms.NumberInput(attrs={'class': 'form-control'}),
            'clases': forms.CheckboxSelectMultiple(),
        }