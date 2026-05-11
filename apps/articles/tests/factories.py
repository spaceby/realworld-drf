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
    slug = factory.faker.Faker(provider='slug')
    title = factory.faker.Faker(provider='name')
    description = factory.faker.Faker('text')
    body = factory.faker.Faker('text')
    author = factory.declarations.SubFactory(AppUserFactory)

    class Meta:
        model = Article
