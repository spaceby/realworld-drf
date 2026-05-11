from typing import TYPE_CHECKING, Any, cast

from django.db import models
from django.http import Http404
from rest_framework import mixins, permissions, serializers, views, viewsets
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from apps.users.models import AppUser

from .filters import ArticleFilter
from .models import Article, ArticleQuerySet, Comment, Tag
from .paginations import ArticlesLimitOffsetPagination, CommentsLimitOffsetPagination
from .serializers import (
    ArticleListDetailSerializer,
    ArticleSerializer,
    CommentDetailSerializer,
    CommentSerializer,
    TagsSerializer,
)

if TYPE_CHECKING:
    from rest_framework.request import Request


class ArticleOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request: Request, view: views.APIView, obj: Article) -> bool:
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.id == obj.author_id  # pyright: ignore[reportAttributeAccessIssue]


class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all().order_by('-updated_at').prefetch_related('tags')
    serializer_class = ArticleSerializer
    list_serializer_class = ArticleListDetailSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, ArticleOwnerOrReadOnly)
    lookup_field = 'slug'
    pagination_class = ArticlesLimitOffsetPagination
    filterset_class = ArticleFilter
    root_field_name = 'article'

    def get_queryset(self) -> models.QuerySet[Article]:
        user: AppUser | None = self.request.user if self.request.user.is_authenticated else None  # pyright: ignore[reportAssignmentType]
        return (
            cast('ArticleQuerySet', super().get_queryset())
            .add_favorites_count()
            .add_is_favorited(user)
            .prefetch_related(
                models.Prefetch('author', queryset=AppUser.objects.all().add_is_follower(user))  # pyright: ignore[reportAttributeAccessIssue]
            )
        )

    def get_serializer_context(self) -> dict[str, Any]:
        user: AppUser | None = self.request.user if self.request.user.is_authenticated else None  # pyright: ignore[reportAssignmentType]
        return {
            'user': user,
            **super().get_serializer_context(),
        }

    def get_serializer_class(self) -> type[serializers.BaseSerializer]:
        if self.action == 'list':
            return self.list_serializer_class
        return super().get_serializer_class()

    def update(self, request: Request, *args: Any, **kwargs: Any) -> Response:
        kwargs['partial'] = True
        return super().update(request, *args, **kwargs)

    @action(detail=True, methods=('post', 'delete'), permission_classes=(IsAuthenticated,))
    def favorite(self, request: Request, slug: str) -> Response:
        article: Article = self.get_object()
        if request.method == 'POST':
            request.user.favorites.add(article)  # pyright: ignore[reportAttributeAccessIssue]
        if request.method == 'DELETE':
            request.user.favorites.remove(article)  # pyright: ignore[reportAttributeAccessIssue]
        if hasattr(article, 'is_favorited'):
            del article.is_favorited  # pyright: ignore[reportAttributeAccessIssue]
        if hasattr(article, 'favorites_count'):
            del article.favorites_count  # pyright: ignore[reportAttributeAccessIssue]
        return Response(self.get_serializer(article, context=self.get_serializer_context()).data)


class ArticleFeedViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = Article.objects.all().distinct().order_by('-updated_at').prefetch_related('author', 'tags')
    serializer_class = ArticleListDetailSerializer
    permission_classes = (IsAuthenticated,)
    pagination_class = ArticlesLimitOffsetPagination
    filterset_class = ArticleFilter

    def get_queryset(self) -> models.QuerySet[Article]:
        return (
            cast('ArticleQuerySet', super().get_queryset())
            .filter(models.Q(favorites=self.request.user) | models.Q(author__followers=self.request.user))
            .add_favorites_count()
            .add_is_favorited(self.request.user)  # pyright: ignore[reportArgumentType]
        )

    def get_serializer_context(self) -> dict[str, Any]:
        user: AppUser | None = self.request.user if self.request.user.is_authenticated else None  # pyright: ignore[reportAssignmentType]
        return {
            'user': user,
            **super().get_serializer_context(),
        }


class CommentOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request: Request, view: views.APIView, obj: Comment) -> bool:
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.id == obj.author_id  # pyright: ignore[reportAttributeAccessIssue]


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().prefetch_related('author')
    serializer_class = CommentSerializer
    list_serializer_class = CommentDetailSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, CommentOwnerOrReadOnly)
    pagination_class = CommentsLimitOffsetPagination
    root_field_name = 'comment'

    def get_serializer_class(self) -> type[serializers.BaseSerializer]:
        if self.action == 'list':
            return self.list_serializer_class
        return super().get_serializer_class()

    def get_article(self) -> Article:
        try:
            return get_object_or_404(Article, slug=self.kwargs['article_slug'])
        except Http404:
            self.root_field_name = 'article'
            raise

    def get_serializer_context(self) -> dict[str, Any]:
        user: AppUser | None = self.request.user if self.request.user.is_authenticated else None  # pyright: ignore[reportAssignmentType]
        return {
            'user': user,
            'article': self.get_article(),
            **super().get_serializer_context(),
        }

    def get_queryset(self) -> models.QuerySet[Comment]:
        return super().get_queryset().filter(article=self.get_article())


@api_view(('GET',))
@permission_classes((AllowAny,))
def tags(request: Request) -> Response:
    serializer = TagsSerializer({'tags': Tag.objects.all()})
    return Response(serializer.data)
