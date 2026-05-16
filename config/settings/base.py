import datetime as dt
import os
from pathlib import Path

import structlog

BASE_DIR = Path(__file__).resolve().parent.parent.parent

# https://docs.djangoproject.com/en/6.0/ref/settings/#installed-apps
INSTALLED_APPS = [
    'unfold',
    'unfold.contrib.filters',
    'unfold.contrib.forms',
    'unfold.contrib.inlines',
    'corsheaders',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'rest_framework_simplejwt',
    'django_structlog',
    'health_check',
    'django_migration_linter',
    'django_filters',
    'rest_framework_nested',
    'apps.users',
    'apps.articles',
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django_structlog.middlewares.RequestMiddleware',
    'apps.users.middleware.TimezoneMiddleware',
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#root-urlconf
ROOT_URLCONF = 'config.urls'

# https://docs.djangoproject.com/en/6.0/ref/settings/#templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # # pyrefly: ignore [implicit-any-empty-container]
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#wsgi-application
WSGI_APPLICATION = 'config.wsgi.application'

# https://docs.djangoproject.com/en/6.0/ref/settings/#databases
DATABASES = {
    'default': {
        'ENGINE': os.environ['DJANGO_DB_ENGINE'],
        'NAME': os.environ['DJANGO_DB_NAME'],
        'USER': os.environ['DJANGO_DB_USER'],
        'PASSWORD': os.environ['DJANGO_DB_PASSWORD'],
        'HOST': os.environ['DJANGO_DB_HOST'],
        'PORT': os.environ['DJANGO_DB_PORT'],
    },
}

# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#language-code
LANGUAGE_CODE = 'en-us'

# https://docs.djangoproject.com/en/6.0/ref/settings/#time-zone
TIME_ZONE = 'UTC'

# https://docs.djangoproject.com/en/6.0/ref/settings/#use-i18n
USE_I18N = False

# https://docs.djangoproject.com/en/6.0/ref/settings/#use-tz
USE_TZ = True

# https://docs.djangoproject.com/en/6.0/ref/settings/#static-url
STATIC_URL = 'static/'

# https://docs.djangoproject.com/en/6.0/ref/settings/#media-url
MEDIA_URL = 'media/'

# https://docs.djangoproject.com/en/6.0/ref/settings/#caches
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': os.environ['DJANGO_REDIS_URL'] + '/1',
        'TIMEOUT': 300,
        'KEY_PREFIX': 'realworld',
        'OPTIONS': {
            'max_connections': 100,
            'retry_on_timeout': True,
            'socket_timeout': 5.0,
            'socket_connect_timeout': 5.0,
        },
    },
    'sessions': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': os.environ['DJANGO_REDIS_URL'] + '/2',
        'TIMEOUT': 60 * 60 * 24 * 30,
        'KEY_PREFIX': 'realworld_session',
        'OPTIONS': {
            'max_connections': 100,
            'retry_on_timeout': True,
        },
    },
}

# https://docs.djangoproject.com/en/6.0/ref/settings/#session-engine
SESSION_ENGINE = 'django.contrib.sessions.backends.cache'

# https://docs.djangoproject.com/en/6.0/ref/settings/#session-cache-alias
SESSION_CACHE_ALIAS = 'sessions'

# https://docs.djangoproject.com/en/6.0/ref/settings/#password-hashers
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.Argon2PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2PasswordHasher',
    'django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher',
    'django.contrib.auth.hashers.ScryptPasswordHasher',
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#auth-user-model
AUTH_USER_MODEL = 'users.AppUser'

# https://docs.djangoproject.com/en/6.0/ref/settings/#append-slash
APPEND_SLASH = False

# https://unfoldadmin.com/docs/configuration/settings/
UNFOLD = {
    'SITE_TITLE': 'Real world',
    'SITE_HEADER': 'Admin panel',
    'ENVIRONMENT': 'config.settings.utils.environment_callback',
    'ENVIRONMENT_TITLE_PREFIX': 'config.settings.utils.environment_title_prefix_callback',
}

# https://www.django-rest-framework.org/api-guide/settings/
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': ('rest_framework_simplejwt.authentication.JWTAuthentication',),
    'DEFAULT_PERMISSION_CLASSES': ('rest_framework.permissions.AllowAny',),
    'DEFAULT_FILTER_BACKENDS': ('django_filters.rest_framework.DjangoFilterBackend',),
    'EXCEPTION_HANDLER': 'apps.utils.exceptions.custom_api_exception_handler',
}

# https://django-rest-framework-simplejwt.readthedocs.io/en/stable/settings.html
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': dt.timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': dt.timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': True,
    'UPDATE_LAST_LOGIN': True,
    'AUTH_HEADER_TYPES': ('Token',),
}

# https://docs.djangoproject.com/en/6.0/ref/settings/#logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'plain_console': {
            '()': structlog.stdlib.ProcessorFormatter,
            'processor': structlog.dev.ConsoleRenderer(),
            'foreign_pre_chain': [
                structlog.contextvars.merge_contextvars,
                structlog.processors.TimeStamper(fmt='iso'),
                structlog.stdlib.add_logger_name,
                structlog.stdlib.add_log_level,
                structlog.stdlib.PositionalArgumentsFormatter(),
            ],
        }
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'plain_console',
        }
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
        'django_structlog': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
        'apps': {
            'handlers': ['console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

structlog.configure(
    processors=[
        structlog.contextvars.merge_contextvars,
        structlog.stdlib.filter_by_level,
        structlog.processors.TimeStamper(fmt='iso'),
        structlog.stdlib.add_logger_name,
        structlog.stdlib.add_log_level,
        structlog.stdlib.PositionalArgumentsFormatter(),
        structlog.processors.StackInfoRenderer(),
        structlog.processors.UnicodeDecoder(),
        structlog.stdlib.ProcessorFormatter.wrap_for_formatter,
    ],
    logger_factory=structlog.stdlib.LoggerFactory(),
    cache_logger_on_first_use=True,
)
