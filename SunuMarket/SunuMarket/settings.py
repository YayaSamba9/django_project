"""
Paramètres Django pour le projet SunuMarket.

Généré par 'django-admin startproject' avec Django 6.0.7.

Pour plus d'informations sur ce fichier, consultez :
https://docs.djangoproject.com/en/6.0/topics/settings/

Pour la liste complète des paramètres et leurs valeurs, consultez :
https://docs.djangoproject.com/en/6.0/ref/settings/
"""
import os
from pathlib import Path
import dotenv

dotenv.load_dotenv()

# Construit les chemins à l'intérieur du projet ainsi : BASE_DIR / 'sous-dossier'.
# BASE_DIR correspond au dossier racine du projet (deux niveaux au-dessus de ce fichier).
BASE_DIR = Path(__file__).resolve().parent.parent


# Paramètres de développement rapide - ne conviennent pas à la production
# Voir https://docs.djangoproject.com/en/6.0/howto/deployment/checklist/

# AVERTISSEMENT DE SÉCURITÉ : gardez secrète la clé utilisée en production !
SECRET_KEY = os.environ.get("SECRET_KEY")

# AVERTISSEMENT DE SÉCURITÉ : ne faites pas tourner l'application avec le mode debug activé en production !
# DEBUG = os.environ.get("DEBUG") == 'True'
DEBUG = False

# Liste des noms de domaine/hôtes autorisés à servir cette application.
# Vide ici car DEBUG=True ; à remplir obligatoirement avant la mise en production
# (ex: ['sunumarket.sn', 'www.sunumarket.sn']).
ALLOWED_HOSTS = ['localhost']

# Définition de l'application

# Liste des applications Django activées pour ce projet.
INSTALLED_APPS = [
    'django.contrib.admin',        # Interface d'administration de Django
    'django.contrib.auth',         # Système d'authentification (utilisateurs, permissions, groupes)
    'django.contrib.contenttypes', # Framework de gestion des types de contenu
    'django.contrib.sessions',     # Gestion des sessions utilisateurs
    'django.contrib.messages',     # Système de messages temporaires (notifications flash)
    'django.contrib.staticfiles',  # Gestion des fichiers statiques (CSS, JS, images)
    'rest_framework',  # Django REST Framework (DRF) : boîte à outils pour créer des API REST avec Django (sérialiseurs, vues génériques, authentification, pagination, etc.) 
    'django_filters',     
    'product.apps.ProductConfig'
]

# Liste des middlewares : composants exécutés à chaque requête/réponse,
# dans l'ordre indiqué pour la requête, puis dans l'ordre inverse pour la réponse.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',            # Ajoute plusieurs protections de sécurité (HTTPS, etc.)
    'django.contrib.sessions.middleware.SessionMiddleware',      # Active la gestion des sessions
    'django.middleware.common.CommonMiddleware',                 # Traitements communs (ex: gestion des URLs)
    'django.middleware.csrf.CsrfViewMiddleware',                 # Protection contre les attaques CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',   # Associe l'utilisateur connecté à la requête
    'django.contrib.messages.middleware.MessageMiddleware',      # Active le système de messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware',   # Protection contre le clickjacking
]

# Chemin vers le module contenant la configuration des URLs principales du projet.
ROOT_URLCONF = 'SunuMarket.urls'

# Configuration du moteur de templates (gabarits HTML).
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Moteur de templates natif de Django
        'DIRS': [],          # Dossiers supplémentaires où chercher des templates (aucun ici)
        'APP_DIRS': True,    # Cherche aussi les templates dans le dossier "templates/" de chaque application
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',         # Ajoute la requête (request) au contexte des templates
                'django.contrib.auth.context_processors.auth',         # Ajoute l'utilisateur connecté (user) au contexte
                'django.contrib.messages.context_processors.messages', # Ajoute les messages flash au contexte
            ],
        },
    },
]

# Chemin vers l'application WSGI utilisée pour le déploiement classique (synchrone).
WSGI_APPLICATION = 'SunuMarket.wsgi.application'


# Base de données
# https://docs.djangoproject.com/en/6.0/ref/settings/#databases

# Configuration de la base de données par défaut.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # Moteur SQLite (fichier local, pratique pour le développement)
        'NAME':os.environ.get("DATABASE_NAME") ,         # Emplacement du fichier de base de données
        'USER': os.environ.get("DATABASE_USER"),
        'PASSWORD': os.environ.get("DATABASE_PASSWORD"),
        'HOST': os.environ.get("DATABASE_HOST"),
        'PORT': os.environ.get("DATABASE_PORT")
    }
}


# Validation des mots de passe
# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators

# Règles appliquées pour valider la robustesse des mots de passe des utilisateurs.
AUTH_PASSWORD_VALIDATORS = [
    {
        # Empêche un mot de passe trop proche des informations personnelles (nom, email, etc.)
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        # Impose une longueur minimale (8 caractères par défaut)
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        # Interdit les mots de passe trop courants (ex: "password123")
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        # Interdit les mots de passe entièrement numériques
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalisation
# https://docs.djangoproject.com/en/6.0/topics/i18n/

# Langue par défaut du site (anglais américain).
LANGUAGE_CODE = 'en-us'

# Fuseau horaire utilisé par le projet.
TIME_ZONE = 'UTC'

# Active le système de traduction de Django (internationalisation).
USE_I18N = True

# Active la gestion des dates/heures "aware" (avec fuseau horaire), au lieu du temps local naïf.
USE_TZ = True


# Fichiers statiques (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/6.0/howto/static-files/

# URL de base utilisée pour servir les fichiers statiques.
STATIC_URL = 'static/'