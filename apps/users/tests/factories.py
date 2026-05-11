from apps.users.models import AppUser

import factory
from pytest_factoryboy import register


@register
class AppUserFactory(factory.django.DjangoModelFactory[AppUser]):
    username = factory.faker.Faker('user_name')
    first_name = factory.faker.Faker('first_name')
    last_name = factory.faker.Faker('last_name')
    email = factory.faker.Faker('email')

    is_active = True
    is_staff = False
    is_customer = True

    class Meta:
        model = AppUser
        django_get_or_create = ('email',)
        skip_postgeneration_save = True

    @factory.helpers.post_generation  # type: ignore[untyped-decorator]
    def password(self: AppUser, create: bool, extracted: str | None) -> None:
        if not create:
            return
        self.set_password(extracted or 'password')
        self.save()
