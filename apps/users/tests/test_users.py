from typing import TYPE_CHECKING

from rest_framework import status

import pytest

if TYPE_CHECKING:
    from rest_framework.response import Response
    from rest_framework.test import APIClient

    from apps.users.tests.factories import AppUserFactory


@pytest.mark.django_db
def test_register_usesr(api_client: APIClient) -> None:
    payload = {
        'user': {
            'username': 'Jacob',
            'email': 'jake@jake.jake',
            'password': 'jakejake',
        }
    }
    resp: Response = api_client.post('/api/users', data=payload, format='json')  # pyrefly: ignore [bad-assignment]
    assert resp.status_code == status.HTTP_201_CREATED

    resp = api_client.post('/api/users', data=payload, format='json')  # pyrefly: ignore [bad-assignment]
    assert resp.status_code == status.HTTP_409_CONFLICT

    resp = api_client.post('/api/users', data={}, format='json')  # pyrefly: ignore [bad-assignment]
    assert resp.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

    resp = api_client.post('/api/users', data={'user': {}}, format='json')  # pyrefly: ignore [bad-assignment]
    assert resp.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


@pytest.mark.django_db
@pytest.mark.parametrize(
    ('payload', 'expected_status'),
    [
        (
            {'user': {'email': 'jake@jake.jake', 'password': 'jakejake'}},
            status.HTTP_200_OK,
        ),
        (
            {'user': {'email': 'jake@jake.jake', 'password': 'wrong_password'}},
            status.HTTP_401_UNAUTHORIZED,
        ),
        (
            {'user': {'email': 'wrong_email@jake.jake', 'password': 'jakejake'}},
            status.HTTP_401_UNAUTHORIZED,
        ),
        ({'user': {}}, status.HTTP_422_UNPROCESSABLE_ENTITY),
    ],
)
def test_login_usesr(
    api_client: APIClient,
    app_user_factory: type[AppUserFactory],
    payload: dict[str, dict[str, str]],
    expected_status: int,
) -> None:
    app_user_factory(email='jake@jake.jake', password='jakejake')

    resp: Response = api_client.post('/api/users/login', data=payload, format='json')  # pyrefly: ignore [bad-assignment]
    assert resp.status_code == expected_status


@pytest.mark.django_db
@pytest.mark.parametrize(
    ('is_authenticated', 'expected_status'),
    [(True, status.HTTP_200_OK), (False, status.HTTP_401_UNAUTHORIZED)],
)
def test_get_user(
    api_client: APIClient,
    app_user_factory: type[AppUserFactory],
    is_authenticated: bool,
    expected_status: int,
) -> None:
    app_user = app_user_factory(email='jake@jake.jake', password='jakejake')

    if is_authenticated:
        api_client.force_authenticate(user=app_user)

    resp: Response = api_client.get('/api/user', format='json')  # pyrefly: ignore [bad-assignment]
    assert resp.status_code == expected_status
