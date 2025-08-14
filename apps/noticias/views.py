from django.http import HttpResponse
from apps.authentication.models import User
from apps.authentication.decorators import perfil_requerido

@perfil_requerido(User.VISITANTE, User.MIEMBRO, User.COLABORADOR)
def noticias_publicas(request):
    return HttpResponse("Noticias públicas para todos.")

@perfil_requerido(User.MIEMBRO, User.COLABORADOR)
def noticias_miembros(request):
    return HttpResponse("Noticias solo para miembros y colaboradores.")

@perfil_requerido(User.COLABORADOR)
def noticias_colaboradores(request):
    return HttpResponse("Noticias solo para colaboradores.")
