from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        (
            "Infoken Permissions",
            {
                "fields": (
                    "role",
                    "must_change_password",
                )
            },
        ),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Infoken Permissions",
            {
                "fields": (
                    "role",
                    "must_change_password",
                )
            },
        ),
    )

    list_display = UserAdmin.list_display + (
        "role",
        "must_change_password",
    )