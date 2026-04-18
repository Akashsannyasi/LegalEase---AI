from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ["email", "first_name", "last_name", "docs_used", "is_verified"]
    search_fields = ["email", "first_name", "mobile"]
    ordering = ["-date_joined"]
    fieldsets = UserAdmin.fieldsets + (
        (
            "LegalEase Info",
            {
                "fields": (
                    "middle_name",
                    "mobile",
                    "is_verified",
                    "docs_used",
                    "docs_limit",
                    "otp",
                )
            },
        ),
    )