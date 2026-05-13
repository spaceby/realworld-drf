import zoneinfo
from typing import TYPE_CHECKING, Self, override

from django.conf import settings
from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models

if TYPE_CHECKING:
    from django.db.models.fields.related_descriptors import RelatedManager

    from apps.articles.models import Article, Comment

timezone_choices = [(tz, tz) for tz in sorted(zoneinfo.available_timezones())]


class CustomerManager(UserManager['AppUser']):
    """Returns only blog users, excluding admin-only accounts."""

    @override
    def get_queryset(self) -> models.QuerySet[AppUser]:
        return super().get_queryset().filter(is_customer=True)


class AppUserQuerySet(models.QuerySet['AppUser']):
    def add_is_follower(self, user: AppUser | None) -> Self:
        if user is None:
            return self

        is_follower_subquery = AppUser.subscriptions.through.objects.filter(
            from_appuser_id=user.id,
            to_appuser_id=models.OuterRef('pk'),
        )
        return self.annotate(is_follower=models.Exists(is_follower_subquery))


class AppUserManager(UserManager['AppUser']):
    @override
    def get_queryset(self) -> AppUserQuerySet:
        return AppUserQuerySet(model=self.model, using=self._db)

    if TYPE_CHECKING:

        @override
        def all(self) -> AppUserQuerySet: ...


class AppUser(AbstractUser):
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    email = models.EmailField('email address', unique=True)
    bio = models.CharField(blank=True)
    subscriptions: models.ManyToManyField[Self, Self] = models.ManyToManyField(
        'self',
        blank=True,
        related_name='followers',
        symmetrical=False,
    )
    favorites: models.ManyToManyField[Article, Self] = models.ManyToManyField(
        'articles.Article', blank=True, related_name='favorites'
    )
    timezone = models.CharField(choices=timezone_choices, default=settings.TIME_ZONE)
    is_customer = models.BooleanField(
        default=False,
        help_text='Designates whether the user can log into this blog.',
    )
    image_url = models.URLField(blank=True)

    objects: AppUserManager = AppUserManager()  # pyrefly: ignore [bad-override]
    customers: CustomerManager = CustomerManager()

    if TYPE_CHECKING:
        id: int

        @property
        def comments(self) -> RelatedManager[Comment]: ...

        @property
        def articles(self) -> RelatedManager[Article]: ...
