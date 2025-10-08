# 0. Clonar Repo del Profe (prueba de hoy)
git clone <URL> 
O USAR GITHUB DESKTOP

# 0.5 Creacion de Ramas
git branch <nombrenuevarama> ej. git branch app1 / git branch app2
git checkout <nombrerama> O git switch <nombrerama>

# 1. 
Crear .gitignore (para que no se suban las cosas al repo)

.venv
_pycache_/
*.sqlite3

# 2 Crear Entorno Virtual y Activar (Windows) y MacOS en TERMINAL
Windows: 
python -m venv .venv
.venv/scripts/activate

MacOS:

python3 -m venv .venv
source .venv/bin/activate

# 3. Instalar Django (TERMINAL)

Windows: pip install django
MacOS-Linux: pip install django

# 4. Crear requirements.txt via pip Freeze
Windows: pip freeze > requirements.txt
MacOS-Linux: pip3 freeze > requirements.txt

# 5. Inicializar Proyecto Django via TERMINAL
django-admin startproject <nombreprojecto> . (ej. django-admin startproject miproyecto .)
!!!!Utilizar punto despues del nombre del proyecto para que se cree en la raiz!!!

# 6. Configurar TEMPLATES y STATIC en settings.py (proyecto principal)
Puede hacerse de dos maneras. Utlizando una variable global para settings.py o importado OS y utizar PATH directamente.

(agregar donde corresponda):

V1: 
    TEMPLATES_DIR = BASE_DIR / 'templates'
    STATIC_DIR = BASE_DIR / 'static'

    'DIRS': [TEMPLATES_DIR], (en TEMPLATES = [])
    LANGUAGE_CODE = 'es-es'
    STATICFILES_DIRS = [STATIC_DIR]

V2:

STATIC_URL = 'static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

# 6.x Creacion Folders 
Crear Carpetas TEMPLATES y STATIC en la RAIZ del Proyecto

# 7. Creacion APP 1 (INICIO)
Utilizar el comando via Terminal para crear una app (nombre a elegir)
Comando: django-admin startapp <nombreaplicacion> (ej. django-admin startapp inicio)

# 8. Configurar URLs de proyecto para derivar a apps Folder Proyecto (miproyecto) en este caso!
En urls.py del proyecto principal (no app recien creada) definimos la importacion de los urls.py de otras apps

Agregamos el modulo include a  (from django.urls import path, include)
Luego agregamos los url como tal en URLPATTERNS = [] -> path('', include('inicio.urls'))

# 9. Crear archivo urls.py en APP nueva creada. ruta: /<nombredeapp>/urls.py
from django.urls import path
from . import views # Esto importa las vistas de la <nombreapp>

app_name = 'inicio' # Se declara el nombre de la APP para diferenciar en caso de que hayan mas apps registradas con nombres iguales.

urlpatterns = [
    path('', views.index, name='index'), #esto importa el index de dicha app (creado en templates)
]

# 10. Crear Vistas de <nombredeapp>
Esto es una referencia para vistas variadas en caso de que se creen multiples vistas

from django.shortcuts import render

def index(request):
    return render(request, 'inicio/index.html') #Esto hace referencia a archivo /templates/<nombreapp>/index.html

# 11. Agregar app a settings.py en configuracion del proyecto principal
Agregar a listado de apps registradas nuestra <nombredeapp>. en 
INSTALLED_APPS = [
    #NO ELIMINAR EL RESTO. SOLO AGREGAR AL FINAL.
    'inicio',
]

# 12. Creacion base.html (en folder TEMPLATES)
Se crea la estructura del proyecto utilizando templates. En este caso el archivo principal de donde deriva el resto. base.html

{% load static %} #Trae archivos STATIC como CSS en caso de que se usen
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %} TITULO Punto Entrada App {% endblock %}</title> #CAMBIAR TITULO
</head>
<body>
        {% block content %}
        {% endblock %}
</body>
</html>

# 13. Creacion de index.html de <nombredeapp>
Crear archivo index.html en /templates/<nombredeapp/index.html>

{% extends "base.html" %} #Trae estructura de el BASE.HTML

{% block title %}Inicio{% endblock %} #TITILO DE LA PESTAÑA

{% block content %} #CONTENIDO RENDERIZADO COMO PARTE DEL BODY
<div class="container">
    <h1>Bienvenido a mi app </h1>
    <p>Esta es la landing page de mi app</p>
{% endblock %}

# 14. Probar inicializacion de APP.
Windows: python manage.py runserver
MacOS: python3 manage.py runserver

# 15. Importacion de Bootstrap y Declaracion de CSS STATIC
En base.html (el que deriva la estructura del resto de las paginas) impotamos los css y scripts que utilizaremos

UTILIZAMOS LINK EN GETBOOTSTRAP.COM CDN o Content Delivery Network

AGREGAR EN TAGS HEAD
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">

## AGREGAR SI O SI BAJO EL LINK
{% block css %}{% endblock %}
Esto sirve para declarar que existe un link CSS y se deriva a las apps hijas.

AGREGAR DESPUES DE </body>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" integrity="sha384-FKyoEForCGlyvwx9Hj09JcYn3nv7wiPVlz7YYwJrWVcXK/BmnVDxM+D2scQbITxI" crossorigin="anonymous"></script>

# 16. Creacion de archivo styles.css en FOLDER static
Creamos en la raiz del proyecto en la carpeta STATIC el siguiente archivo. (static/css/styles.css)

Luego importamos el archivo css con un link en los tags HEAD de el archivo base.html
<link rel="stylesheet" type="text/css" href="{% static 'css/styles.css' %}">

# 17. NAVBAR BOOTSTRAP
Ir a bootstrap (pagina) -> DOCS -> COMPONENTS -> NAVBAR
Copiar codigo de navbar seleccionada y utilizar <a class="nav-link" href="{% url 'inicio:index' %}">Inicio</a> para generar los links de navegacion.