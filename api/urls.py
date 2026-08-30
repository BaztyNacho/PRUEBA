from django.urls import path, include
from rest_framework import routers
from api import views

router = routers.DefaultRouter()
router.register(r'programmers', views.ProgrammerViewSet)

urlpatterns = [
    path('', views.estudiantes_api_view, name='api_root'),
    path('', include(router.urls)),
]