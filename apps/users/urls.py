from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import views

app_name = 'users'

router = SimpleRouter(trailing_slash=False)
router.register('profiles', views.ProfileViewSet, basename='profile')

urlpatterns = [
    path('users', views.RegistrationView.as_view(), name='registration'),
    path('users/login', views.AuthenticationView.as_view(), name='authentication'),
    path('user', views.UserView.as_view(), name='user'),
    path('', include(router.urls)),
]
