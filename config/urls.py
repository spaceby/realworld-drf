import os

from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView
from health_check.views import HealthCheckView
from redis.asyncio import Redis

api_urlpatterns = [
    path('', include('apps.users.urls', namespace='users')),
    path('', include('apps.articles.urls', namespace='articles')),
]

urlpatterns = [
    path('api/', include((api_urlpatterns, 'api'), namespace='api')),
    path('admin/', admin.site.urls),
    path(
        'health/',
        HealthCheckView.as_view(
            checks=[  # optional, default is all but 3rd party checks
                'health_check.Cache',
                'health_check.Database',
                (
                    'health_check.contrib.redis.Redis',
                    {'client_factory': lambda: Redis.from_url(os.environ['DJANGO_REDIS_URL'])},
                ),
            ],
        ),
    ),
    path(
        'api/redoc/',
        TemplateView.as_view(template_name='redoc.html', extra_context={'schema_url': '/static/openapi.yml'}),
        name='redoc',
    ),
]

if settings.DEBUG:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()

    from django.conf.urls.static import static

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
