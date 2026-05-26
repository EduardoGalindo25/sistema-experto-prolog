from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='landing'),
    path('historial/', views.historial, name='historial'),
    path('asistente/inicio/', views.akinator_init, name='akinator_init'),
    path('asistente/pregunta/', views.akinator_step, name='akinator_step'),
]
