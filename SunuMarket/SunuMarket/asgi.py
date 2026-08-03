"""
Configuration ASGI pour le projet SunuMarket.

Ce fichier expose l'objet ASGI appelable sous forme d'une variable
de niveau module nommée ``application``.

Pour plus d'informations sur ce fichier, consultez :
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os  # Module standard pour interagir avec le système d'exploitation (ici, les variables d'environnement)

from django.core.asgi import get_asgi_application  # Fonction Django qui construit l'application ASGI

# Définit la variable d'environnement DJANGO_SETTINGS_MODULE, qui indique à Django
# quel fichier de paramètres utiliser (SunuMarket/settings.py).
# setdefault ne modifie rien si la variable est déjà définie ailleurs (ex: par le serveur de déploiement).
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SunuMarket.settings')

# Crée l'objet application ASGI. C'est ce point d'entrée que les serveurs
# asynchrones (Daphne, Uvicorn, etc.) utilisent pour communiquer avec Django
# et gérer les requêtes de façon asynchrone (WebSockets, HTTP long-polling, etc.)
application = get_asgi_application()