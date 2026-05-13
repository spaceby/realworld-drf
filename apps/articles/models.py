from typing import TYPE_CHECKING, Self, override

from django.db import models

from apps.users.models import AppUser

if TYPE_CHECKING:
    from django.db.models import Manager
    from django.db.models.fields.related_descriptors import RelatedManager


class Tag(models.Model):
    name = models.CharField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @override
    def __str__(self) -> str:
        return f'Tags {self.name} ({self.id or "-"})'

    if TYPE_CHECKING:
        id: int

        @property
        def articles(self) -> Manager[Article]: ...


class ArticleQuerySet(models.QuerySet['Article']):
    def add_favorites_count(self) -> Self:
        return self.annotate(favorites_count=models.Count('favorites'))

    def add_is_favorited(self, user: AppUser | None) -> Self:
        if user is None:
            return self

        is_favorited_subquery = AppUser.favorites.through.objects.filter(
            appuser_id=user.id, article_id=models.OuterRef('pk')
        )
        return self.annotate(is_favorited=models.Exists(is_favorited_subquery))


class ArticleManager(models.Manager['Article']):
    @override
    def get_queryset(self) -> ArticleQuerySet:
        return ArticleQuerySet(model=self.model, using=self._db)


class Article(models.Model):
    slug = models.SlugField(max_length=250, unique=True)
    title = models.CharField()
    description = models.TextField()
    body = models.TextField()
    tags: models.ManyToManyField[Tag, Self] = models.ManyToManyField(Tag, blank=True, related_name='articles')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    author: models.ForeignKey[AppUser] = models.ForeignKey(
        'users.AppUser',
        on_delete=models.CASCADE,  # type: ignore  # noqa: PGH003
        related_name='articles',
    )

    objects = ArticleManager()

    @override
    def __str__(self) -> str:
        return f'{self.title} ({self.id or "-"})'

    if TYPE_CHECKING:
        id: int
        author_id: int
        is_favorited: bool
        favorites_count: int

        @property
        def favorites(self) -> RelatedManager[AppUser]: ...

        @property
        def comments(self) -> RelatedManager[Comment]: ...


class Comment(models.Model):
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='comments')  # type: ignore[arg-type]
    author: models.ForeignKey[AppUser] = models.ForeignKey(
        'users.AppUser',
        on_delete=models.CASCADE,  # type: ignore[arg-type]
        related_name='comments',
    )

    @override
    def __str__(self) -> str:
        return f'{self.body} ({self.id or "-"})'

    if TYPE_CHECKING:
        id: int
        author_id: int
