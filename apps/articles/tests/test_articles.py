from typing import TYPE_CHECKING

from django.db import connection
from django.test.utils import CaptureQueriesContext

import pytest

if TYPE_CHECKING:
    from rest_framework.response import Response
    from rest_framework.test import APIClient

    from apps.articles.tests.factories import ArticleFactory
    from apps.users.models import AppUser
    from apps.users.tests.factories import AppUserFactory


@pytest.mark.django_db
def test_get_articles(
    api_client: APIClient,
    article_factory: type[ArticleFactory],
) -> None:
    article_factory.create_batch(10)
    with CaptureQueriesContext(connection) as ctx:
        api_client.get('/api/articles', format='json')

    assert ctx.final_queries is not None
    assert ctx.final_queries < 5


@pytest.mark.django_db
def test_authenticate_get_articles(
    api_client: APIClient,
    article_factory: type[ArticleFactory],
    app_user_factory: type[AppUserFactory],
) -> None:
    user: AppUser = app_user_factory()  # pyrefly: ignore [bad-assignment]
    user_2: AppUser = app_user_factory()  # pyrefly: ignore [bad-assignment]
    articles = article_factory.create_batch(10)
    for article in articles:
        article.favorites.set([user, user_2])

    api_client.force_authenticate(user=user)
    with CaptureQueriesContext(connection) as ctx:
        resp: Response = api_client.get('/api/articles', format='json')  # pyrefly: ignore [bad-assignment]

    assert ctx.final_queries is not None
    assert ctx.final_queries < 5
    assert resp.data['articles'][0]['favoritesCount'] == 2  # pyrefly: ignore [unsupported-operation]
    assert resp.data['articles'][0]['favorited'] is True  # pyrefly: ignore [unsupported-operation]
