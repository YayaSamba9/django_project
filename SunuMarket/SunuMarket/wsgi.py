"""
Configuration WSGI pour le projet SunuMarket.

Ce fichier expose l'objet WSGI appelable sous forme d'une variable
de niveau module nommée ``application``.

Pour plus d'informations sur ce fichier, consultez :
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os  # Module standard pour interagir avec le système d'exploitation (ici, les variables d'environnement)

from django.core.wsgi import get_wsgi_application  # Fonction Django qui construit l'application WSGI

# Définit la variable d'environnement DJANGO_SETTINGS_MODULE, qui indique à Django
# quel fichier de paramètres utiliser (SunuMarket/settings.py).
# setdefault ne modifie rien si la variable est déjà définie ailleurs (ex: par le serveur de déploiement).
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SunuMarket.settings')

# Crée l'objet application WSGI. C'est ce point d'entrée que les serveurs web
# traditionnels (Gunicorn, uWSGI, Apache/mod_wsgi, etc.) utilisent pour
# communiquer avec Django et gérer les requêtes HTTP de façon synchrone.
application = get_wsgi_application()