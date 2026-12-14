
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):

    fieldsets = BaseUserAdmin.fieldsets + (
        ("BuildGuard AI Access", {
            "fields": ("role", "approval_status")
        }),
    )

    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ("BuildGuard AI Access", {
            "fields": ("email", "role", "approval_status")
        }),
    )

    list_display = (
        "username",
        "email",
        "role",
        "approval_status",
        "is_active",
        "is_staff",
    )

    list_filter = ("role", "approval_status", "is_active")
