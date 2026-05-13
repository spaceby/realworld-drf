from typing import TYPE_CHECKING, Any, override

from django.contrib.auth import authenticate
from rest_framework import mixins, status, views, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from apps.users.models import AppUser

from .serializers import (
    AuthenticationSerializer,
    ProfileSerializer,
    RegistrationSerializer,
    UpdateUserSerializer,
    UserSerializer,
)

if TYPE_CHECKING:
    from rest_framework.request import Request


class RegistrationView(views.APIView):
    permission_classes = (AllowAny,)
    root_field_name = 'user'

    def post(self, request: Request) -> Response:
        register_serializer = RegistrationSerializer(data=request.data)
        register_serializer.is_valid(raise_exception=True)

        user: AppUser = register_serializer.save()  # type: ignore  # noqa: PGH003

        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


class AuthenticationView(views.APIView):
    permission_classes = (AllowAny,)
    root_field_name = 'user'

    def post(self, request: Request) -> Response:
        authentication_serializer = AuthenticationSerializer(data=request.data)
        authentication_serializer.is_valid(raise_exception=True)

        user: AppUser = authenticate(**authentication_serializer.validated_data)  # type: ignore  # noqa: PGH003
        if user is None:
            return Response(data={'errors': {'credentials': ['invalid']}}, status=status.HTTP_401_UNAUTHORIZED)

        return Response(UserSerializer(user).data, status=status.HTTP_200_OK)


class UserView(views.APIView):
    permission_classes = (IsAuthenticated,)
    serializer = UserSerializer
    root_field_name = 'users'

    def get(self, request: Request) -> Response:
        serializer = self.serializer(self.request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request: Request) -> Response:
        update_serializer = UpdateUserSerializer(self.request.user, data=request.data, partial=True)
        update_serializer.is_valid(raise_exception=True)
        update_serializer.save()

        serializer = self.serializer(update_serializer.instance)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request: Request) -> Response:
        update_serializer = UpdateUserSerializer(self.request.user, data=request.data, partial=True)
        update_serializer.is_valid(raise_exception=True)
        update_serializer.save()

        serializer = self.serializer(update_serializer.instance)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProfileViewSet(mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = AppUser.customers.all()
    serializer_class = ProfileSerializer
    permission_classes = (IsAuthenticatedOrReadOnly,)
    lookup_field = 'username'
    root_field_name = 'profile'

    @override
    def get_serializer_context(self) -> dict[str, Any]:
        user: AppUser | None = self.request.user if self.request.user.is_authenticated else None  # type: ignore  # noqa: PGH003
        return {
            'user': user,
            **super().get_serializer_context(),
        }

    @action(detail=True, methods=('post', 'delete'), permission_classes=(IsAuthenticated,))
    def follow(self, request: Request, username: str) -> Response:
        profile: AppUser = self.get_object()
        if request.method == 'POST':
            request.user.subscriptions.add(profile)  # type: ignore  # noqa: PGH003
        if request.method == 'DELETE':
            request.user.subscriptions.remove(profile)  # type: ignore  # noqa: PGH003
        return Response(self.get_serializer(profile, context=self.get_serializer_context()).data)
