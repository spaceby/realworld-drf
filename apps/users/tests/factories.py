from apps.users.models import AppUser

import factory
from pytest_factoryboy import register


@register
class AppUserFactory(factory.django.DjangoModelFactory[AppUser]):
    username = factory.Faker('user_name')
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    email = factory.Faker('email')

    is_active = True
    is_staff = False
    is_customer = True

    class Meta:
        model = AppUser
        django_get_or_create = ('email',)
        skip_postgeneration_save = True

    @factory.post_generation
    @staticmethod
    def password(obj: AppUser, create: bool, extracted: str | None) -> None:
        if not create:
            return
        obj.set_password(extracted or 'password')
        obj.save()
