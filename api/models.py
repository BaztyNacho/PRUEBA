from django.db import models

class programmer(models.Model):
    fullname = models.CharField(max_length=100)
    nickname = models.CharField(max_length=100)
    language = models.CharField(max_length=100)
    age = models.PositiveSmallIntegerField()
    is_active = models.BooleanField(default=True)

class Clase(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Estudiante(models.Model):
    numero = models.PositiveIntegerField(unique=True)
    nombre_titular = models.CharField(max_length=100)
    salon = models.PositiveIntegerField()
    clases = models.ManyToManyField(Clase, related_name='estudiantes')

    def __str__(self):
        return f"{self.numero} - {self.nombre_titular}"