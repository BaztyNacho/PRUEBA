from django.contrib import admin
from .models import programmer, Clase, Estudiante

admin.site.site_header = "Mi Empresa — Administración"
admin.site.site_title = "Mi Empresa Admin"

# Register your models here.
admin.site.register(programmer)
admin.site.register(Clase)
admin.site.register(Estudiante)