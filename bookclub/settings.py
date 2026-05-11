import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-restoring-this-project'
DEBUG = True  # Вмикаємо для розробки
ALLOWED_HOSTS = []
# Вказуємо Django використовувати нашу кастомну модель користувача
AUTH_USER_MODEL = 'library_app.User'

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'library_app', # Твій основний додаток
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'bookclub.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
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

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'bookclub_db',       
        'USER': 'root',   
        'PASSWORD': '',   
        'HOST': '127.0.0.1', 
        'PORT': '3307',
    }
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
# Налаштування статичних файлів (CSS, JavaScript, Images)
STATIC_URL = 'static/'

# Це дозволить Django знайти папку static у корені твого проєкту
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'static'),
]

