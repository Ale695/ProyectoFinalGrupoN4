from django.urls import path
from . import views

urlpatterns = [
    path('publicas/', views.noticias_publicas, name='noticias_publicas'),
    path('miembros/', views.noticias_miembros, name='noticias_miembros'),
    path('colaboradores/', views.noticias_colaboradores, name='noticias_colaboradores'),
]
