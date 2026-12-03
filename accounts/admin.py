from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        ('CaseZero Information', {
            'fields': ('full_name', 'role', 'bio', 'avatar')
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('CaseZero Information', {
            'fields': ('full_name', 'email', 'role')
        }),
    )

    list_display = (
        'username',
        'email',
        'full_name',
        'role',
        'is_staff',
        'is_active',
    )