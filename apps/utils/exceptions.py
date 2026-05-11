from typing import TYPE_CHECKING, Any

from django.core.exceptions import PermissionDenied, ValidationError as DjangoValidationError
from django.http import Http404
from rest_framework import exceptions, status, views
from rest_framework.response import Response
from rest_framework.serializers import as_serializer_error
from rest_framework.views import exception_handler

if TYPE_CHECKING:
    from collections.abc import Generator

    from rest_framework.response import Response


def get_error_detail_codes(data: Any) -> Generator[str | None]:  # noqa: ANN401
    if isinstance(data, dict):
        for value in data.values():
            yield from get_error_detail_codes(value)
    if isinstance(data, list):
        for item in data:
            yield from get_error_detail_codes(item)
    if isinstance(data, exceptions.ErrorDetail):
        yield data.code


def custom_api_exception_handler(exc: Exception, context: dict[Any, Any]) -> Response | None:
    if isinstance(exc, DjangoValidationError):
        exc = exceptions.ValidationError(as_serializer_error(exc))

    if isinstance(exc, Http404):
        exc = exceptions.NotFound('not found')

    if isinstance(exc, PermissionDenied):
        exc = exceptions.PermissionDenied()

    resp = exception_handler(exc, context=context)

    if resp is None:
        return resp

    view = context.get('view')
    root_field_name = getattr(view, 'root_field_name', None) if isinstance(view, views.APIView) else None

    if resp.status_code == status.HTTP_401_UNAUTHORIZED:
        resp.data = {'errors': {'token': ['is missing']}}
        return resp

    if resp.status_code == status.HTTP_403_FORBIDDEN:
        data: list[Any] | dict[str, Any] = ['forbidden']
        if root_field_name:
            data = {root_field_name: data}
        resp.data = {'errors': data}
        return resp

    if root_field_name and resp.status_code == status.HTTP_404_NOT_FOUND:
        data = ['not found']
        if root_field_name:
            data = {root_field_name: data}
        resp.data = {'errors': data}
        return resp

    if isinstance(exc, exceptions.APIException) and isinstance(exc.detail, (list, dict)):
        data = resp.data  # type: ignore  # noqa: PGH003
        if root_field_name and isinstance(data, dict) and root_field_name in data:
            data = data[root_field_name]

        resp.data = {'errors': data}
        if resp.status_code == status.HTTP_400_BAD_REQUEST:
            codes = set(get_error_detail_codes(data))
            if codes == {'unique'}:
                resp.status_code = status.HTTP_409_CONFLICT
            else:
                resp.status_code = status.HTTP_422_UNPROCESSABLE_ENTITY
        return resp

    return resp
