from typing import TYPE_CHECKING, override

from rest_framework.permissions import BasePermission

if TYPE_CHECKING:
    from django.http import HttpRequest
    from rest_framework import views


class IsCustomer(BasePermission):
    @override
    def has_permission(self, request: HttpRequest, view: views.APIView) -> bool:  # pyrefly: ignore [bad-override]
        return request.user.is_customer  # type: ignore  # noqa: PGH003
