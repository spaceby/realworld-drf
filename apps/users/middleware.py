import zoneinfo
from typing import TYPE_CHECKING

from django.utils import timezone

if TYPE_CHECKING:  # pragma: no cover
    from collections.abc import Awaitable, Callable

    from django.http import HttpRequest, HttpResponse


class TimezoneMiddleware:
    def __init__(
        self,
        get_response: Callable[[HttpRequest], HttpResponse | Awaitable[HttpResponse]],
    ) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse | Awaitable[HttpResponse]:
        if request.user.is_authenticated:
            tzname = request.user.timezone  # pyright: ignore[reportAttributeAccessIssue]
            if tzname:
                timezone.activate(zoneinfo.ZoneInfo(tzname))
            else:
                timezone.deactivate()
        return self.get_response(request)
