from django.contrib import admin
from django.urls import path, include
from api import views as api_views

urlpatterns = [
    path('django-admin/', admin.site.urls),
    path('api/', include('api.urls')),

    # Páginas del sitio (templates)
    path('', api_views.home, name='home'),
    path('quienes-somos/', api_views.quienes_somos, name='quienes_somos'),
    path('servicios/', api_views.servicios, name='servicios'),
    path('contacto/', api_views.contacto, name='contacto'),

    # Panel de administración personalizado
    path('admin/', api_views.panel_home, name='panel_home'),

    # CRUD Programadores
    path('admin/programadores/', api_views.programmer_list, name='programmer_list'),
    path('admin/programadores/nuevo/', api_views.programmer_create, name='programmer_create'),
    path('admin/programadores/<int:pk>/editar/', api_views.programmer_update, name='programmer_update'),
    path('admin/programadores/<int:pk>/eliminar/', api_views.programmer_delete, name='programmer_delete'),

    # CRUD Clases
    path('admin/clases/', api_views.clase_list, name='clase_list'),
    path('admin/clases/nuevo/', api_views.clase_create, name='clase_create'),
    path('admin/clases/<int:pk>/editar/', api_views.clase_update, name='clase_update'),
    path('admin/clases/<int:pk>/eliminar/', api_views.clase_delete, name='clase_delete'),

    # CRUD Estudiantes
    path('admin/estudiantes/', api_views.estudiante_list, name='estudiante_list'),
    path('admin/estudiantes/nuevo/', api_views.estudiante_create, name='estudiante_create'),
    path('admin/estudiantes/<int:pk>/editar/', api_views.estudiante_update, name='estudiante_update'),
    path('admin/estudiantes/<int:pk>/eliminar/', api_views.estudiante_delete, name='estudiante_delete'),
]