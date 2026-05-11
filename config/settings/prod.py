import os

from corsheaders.defaults import default_headers

from .base import *

# https://docs.djangoproject.com/en/6.0/ref/settings/#secret-key
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')

# https://docs.djangoproject.com/en/6.0/ref/settings/#debug
DEBUG = False

# https://docs.djangoproject.com/en/6.0/ref/settings/#allowed-hosts
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(' ')

# https://docs.djangoproject.com/en/6.0/ref/settings/#csrf-trusted-origins
CSRF_TRUSTED_ORIGINS = os.environ.get('DJANGO_CSRF_TRUSTED_ORIGINS', '').split(' ')

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django_structlog.middlewares.RequestMiddleware',
    'apps.users.middleware.TimezoneMiddleware',
]

STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'static'

# Опционально: включение кэширования и сжатия (gzip/brotli)
STORAGES = {
    'staticfiles': {
        'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage',
    },
}

# https://docs.djangoproject.com/en/6.0/ref/settings/#secure-proxy-ssl-header
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# https://docs.djangoproject.com/en/6.0/ref/settings/#session-cookie-secure
# SESSION_COOKIE_SECURE = True  # noqa: ERA001

# https://docs.djangoproject.com/en/6.0/ref/settings/#csrf-cookie-secure
# CSRF_COOKIE_SECURE = True  # noqa: ERA001

# https://pypi.org/project/django-cors-headers/
CORS_ALLOW_CREDENTIALS = True

# https://pypi.org/project/django-cors-headers/
CORS_ALLOWED_ORIGINS = os.environ.get('DJANGO_CORS_ALLOWED_ORIGINS', '').split(' ')

# https://pypi.org/project/django-cors-headers/
CORS_ALLOW_HEADERS = [*list(default_headers), 'accept-encoding']

# https://pypi.org/project/django-cors-headers/
CORS_URLS_REGEX = r'^/api/.*$'
