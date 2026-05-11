from .base import *

# https://docs.djangoproject.com/en/6.0/ref/settings/#secret-key
SECRET_KEY = 'very_very_really_very_long_the_secret_key_it_really_very_long_dont_doubt'  # noqa: S105

# https://docs.djangoproject.com/en/6.0/ref/settings/#debug
DEBUG = True

# https://docs.djangoproject.com/en/6.0/ref/settings/#allowed-hosts
ALLOWED_HOSTS = ['*']

# https://docs.djangoproject.com/en/6.0/ref/settings/#installed-apps
INSTALLED_APPS = [
    *INSTALLED_APPS,
    'debug_toolbar',
    'django_extensions',
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#middleware
MIDDLEWARE = [
    'debug_toolbar.middleware.DebugToolbarMiddleware',
    *MIDDLEWARE,
]

# https://docs.djangoproject.com/en/6.0/ref/settings/#static-root
STATIC_ROOT = BASE_DIR / 'static'

# https://docs.djangoproject.com/en/6.0/ref/settings/#media-root
MEDIA_ROOT = BASE_DIR / 'media'

# https://docs.djangoproject.com/en/6.0/ref/settings/#internal-ips
INTERNAL_IPS = ['127.0.0.1', '172.18.0.1']


from rich.traceback import install as rich_traceback_install  # noqa: E402

rich_traceback_install()
