from rest_framework import serializers
from .models import programmer, Estudiante


class ProgrammerSerializer(serializers.ModelSerializer):
    class Meta:
        model = programmer
        fields = '__all__'


class EstudianteAPISerializer(serializers.ModelSerializer):
    clases = serializers.StringRelatedField(many=True)

    class Meta:
        model = Estudiante
        fields = ['numero', 'nombre_titular', 'salon', 'clases']