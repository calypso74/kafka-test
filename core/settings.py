import os
from pathlib import Path

# Cette ligne est obligatoire pour Django
STATIC_URL = 'static/'


# 1. Définition de la racine du projet (le dossier où se trouve manage.py)
BASE_DIR = Path(__file__).resolve().parent.parent
# Optionnel mais recommandé pour éviter d'autres erreurs plus tard
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # On force Django à regarder dans /code/weather/templates
        'DIRS': [os.path.join(BASE_DIR, 'weather', 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

INSTALLED_APPS = [
    'daphne',      # DOIT être en premier
    'channels',
    'weather',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

ROOT_URLCONF = 'core.urls'
# On dit à Django d'utiliser Daphne pour l'ASGI (WebSockets)
ASGI_APPLICATION = 'core.asgi.application'

# Configuration des couches de canaux (utile pour faire communiquer les consommateurs)
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels.layers.InMemoryChannelLayer",
    },
}

# Autoriser Docker
ALLOWED_HOSTS = ['*']

# NE PAS LAISSER VIDE
SECRET_KEY = 'django-insecure-ma-super-cle-de-test-kafka-2026'

# Assurez-vous aussi que DEBUG est à True pour voir les erreurs
DEBUG = True

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',  # <-- Doit être AVANT Auth
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware', # <-- Requis par l'Admin
    'django.contrib.messages.middleware.MessageMiddleware',      # <-- Requis par l'Admin
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]