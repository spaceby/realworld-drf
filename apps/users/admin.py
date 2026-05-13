from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin, UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group
from django.utils.translation import gettext_lazy as _
from unfold.admin import ModelAdmin
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from .models import AppUser

admin.site.unregister(Group)


@admin.register(AppUser)
class UserAdmin(BaseUserAdmin, ModelAdmin):  # pyrefly: ignore [implicit-any-type-argument]
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm
    compressed_fields = True
    list_filter_sheet = False
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_customer')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'id')
    list_filter = ('is_active', 'is_customer', 'is_staff', 'is_superuser')
    readonly_fields = ('date_joined', 'last_login')
    fieldsets = (
        (
            _('Personal info'),
            {'classes': ['tab'], 'fields': ('first_name', 'last_name', 'email', 'timezone', 'username', 'password')},
        ),
        (
            _('Blog'),
            {'classes': ['tab'], 'fields': ('is_customer', 'bio', 'subscriptions', 'favorites', 'image_url')},
        ),
        (
            _('Permissions'),
            {'classes': ['tab'], 'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')},
        ),
        (
            _('Important dates'),
            {'classes': ['tab'], 'fields': ('last_login', 'date_joined')},
        ),
    )
    conditional_fields = {
        'bio': 'is_customer == true',
        'subscriptions': 'is_customer == true',
        'favorites': 'is_customer == true',
        'image_url': 'is_customer == true',
    }


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    compressed_fields = True
    list_filter_sheet = False
