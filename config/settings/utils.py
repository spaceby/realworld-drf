import os
from typing import TYPE_CHECKING

from django.conf import settings

if TYPE_CHECKING:
    from collections.abc import Sequence

    from django.http import HttpRequest


def environment_callback(request: HttpRequest) -> Sequence[str]:
    if settings.DEBUG:
        return ('Development', 'danger')  # info, danger, warning, success

    title = os.environ.get('DJANGO_ENVIRONMENT_TITLE')
    if title:
        return (title, 'success')

    return ('Not implemented', 'warning')


def environment_title_prefix_callback(request: HttpRequest) -> str:
    if settings.DEBUG:
        return 'Development |'
    return ''
