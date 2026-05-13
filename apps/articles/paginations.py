from typing import Any, override

from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response


class ArticlesLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 20
    max_limit = 10000

    @override
    def get_paginated_response(self, data: dict[str, Any]) -> Response:
        return Response({'articles': data, 'articlesCount': self.count})


class CommentsLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 10000
    max_limit = 10000

    @override
    def get_paginated_response(self, data: dict[str, Any]) -> Response:
        return Response({'comments': data})
