# Proyecto Final Grupo N°4

## Descripción
Este proyecto es un blog de noticias sobre robótica con sistema de usuarios:
- Visitante
- Miembro
- Colaborador

## Funcionalidades
- Registro e inicio de sesión
- Control de permisos por tipo de perfil
- Navbar dinámico según usuario
- CRUD de noticias

## Instalación
1. Clonar repositorio
2. Crear entorno virtual y activar
3. Instalar dependencias: `pip install -r requirements.txt`
4. Migrar base de datos: `python manage.py migrate`
5. Crear superusuario: `python manage.py createsuperuser`
6. Ejecutar servidor: `python manage.py runserver`
