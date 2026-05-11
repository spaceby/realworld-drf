from typing import TYPE_CHECKING

from django.db import connection
from django.test.utils import CaptureQueriesContext

import pytest

if TYPE_CHECKING:
    from rest_framework.test import APIClient

    from apps.articles.tests.factories import ArticleFactory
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

    user = app_user_factory()
    user_2 = app_user_factory()
    articles = article_factory.create_batch(10)
    for article in articles:
        article.favorites.set([user, user_2])  # type: ignore  # noqa: PGH003

    api_client.force_authenticate(user=user)
    with CaptureQueriesContext(connection) as ctx:
        resp = api_client.get('/api/articles', format='json')

    assert ctx.final_queries is not None
    assert ctx.final_queries < 5
    assert resp.data['articles'][0]['favoritesCount'] == 2  # pyright: ignore[reportIndexIssue]
    assert resp.data['articles'][0]['favorited'] is True  # pyright: ignore[reportIndexIssue]
