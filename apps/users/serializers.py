from typing import Any, cast, override

from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from rest_framework_simplejwt.tokens import RefreshToken

from apps.utils.serializers import NullCharFieldsMixin

from .models import AppUser


class UserDetailSerializer(NullCharFieldsMixin, serializers.ModelSerializer):
    token = serializers.SerializerMethodField()

    class Meta:
        model = AppUser
        fields = ('email', 'token', 'username', 'bio', 'image', 'password')
        extra_kwargs = {
            'email': {
                'error_messages': {'blank': "can't be blank"},
                'allow_blank': False,
                'validators': [UniqueValidator(queryset=AppUser.objects.all(), message='has already been taken')],
            },
            'username': {
                'error_messages': {'blank': "can't be blank"},
                'allow_blank': False,
                'validators': [UniqueValidator(queryset=AppUser.objects.all(), message='has already been taken')],
            },
            'password': {'write_only': True, 'error_messages': {'blank': "can't be blank"}, 'allow_blank': False},
            'image': {'source': 'image_url', 'allow_null': True},
            'bio': {'allow_null': True},
        }

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        fields = kwargs.pop('fields', None)
        remove_unique = kwargs.pop('remove_unique', False)

        super().__init__(*args, **kwargs)

        if fields is not None:
            for field_name in set(self.fields) - set(fields):
                self.fields.pop(field_name)

        if remove_unique:
            for field_name in ('email', 'username'):
                if field_name in self.fields:
                    self.fields[field_name].validators = []

    @override
    def bind(self, field_name: str, parent: serializers.BaseSerializer) -> None:
        super().bind(field_name, parent)
        self.instance = self.parent.instance  # pyrefly: ignore [missing-attribute]

    def get_token(self, user: AppUser) -> str:
        token = RefreshToken.for_user(user)
        return str(token.access_token)


class UserSerializer(serializers.ModelSerializer):
    user = UserDetailSerializer(source='*')

    class Meta:
        model = AppUser
        fields = ('user',)

    @override
    def create(self, validated_data: dict[str, Any]) -> AppUser:
        password = validated_data.pop('password')
        user = AppUser(**validated_data, is_customer=True)
        user.set_password(password)
        user.save()
        return user


class UpdateUserSerializer(UserSerializer):
    user = UserDetailSerializer(source='*', fields=('username', 'email', 'bio', 'image'))


class RegistrationSerializer(UserSerializer):
    user = UserDetailSerializer(source='*', fields=('username', 'email', 'password'))


class AuthenticationSerializer(UserSerializer):
    user = UserDetailSerializer(source='*', fields=('email', 'password'), remove_unique=True)


class ProfileDetailSerializer(NullCharFieldsMixin, serializers.ModelSerializer):
    following = serializers.SerializerMethodField()

    class Meta:
        model = AppUser
        fields = ('username', 'bio', 'image', 'following')
        extra_kwargs = {
            'image': {'source': 'image_url'},
        }

    def get_following(self, profile: AppUser) -> bool:
        if self.context['user'] is None:
            return False
        if hasattr(profile, 'is_follower'):
            return profile.is_follower
        return cast('bool', self.context['user'].subscriptions.filter(id=profile.id).exists())


class ProfileSerializer(serializers.ModelSerializer):
    profile = ProfileDetailSerializer(source='*')

    class Meta:
        model = AppUser
        fields = ('profile',)


__all__ = (
    'AuthenticationSerializer',
    'ProfileSerializer',
    'RegistrationSerializer',
    'UpdateUserSerializer',
    'UserSerializer',
)
