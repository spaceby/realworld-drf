from typing import TYPE_CHECKING

from rest_framework.test import APIClient

import pytest

if TYPE_CHECKING:
    from apps.users.models import AppUser


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def auth_api_client(app_user: AppUser) -> APIClient:
    client = APIClient()
    client.force_authenticate(user=app_user)
    return client


pytest_plugins = [
    'apps.users.tests.factories',
    'apps.articles.tests.factories',
]
