from apps.articles.models import Article, Tag
from apps.users.tests.factories import AppUserFactory

import factory
from pytest_factoryboy import register


@register
class TagFactory(factory.django.DjangoModelFactory[Tag]):
    class Meta:
        model = Tag


@register
class ArticleFactory(factory.django.DjangoModelFactory[Article]):
    slug = factory.Faker(provider='slug')
    title = factory.Faker(provider='name')
    description = factory.Faker('text')
    body = factory.Faker('text')
    author = factory.SubFactory(AppUserFactory)

    class Meta:
        model = Article
