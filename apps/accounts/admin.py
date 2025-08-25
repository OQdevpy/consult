from django.contrib.auth.admin import UserAdmin
from apps.accounts.models import Subscribe, User
from django.contrib import admin


@admin.register(User)
class UserAdmin(UserAdmin):
    list_display = ("id", "username", "email", "is_staff", "last_login", "date_joined")
    list_display_links = (
        "id",
        "email",
    )
    readonly_fields = ("date_joined", "last_login")
    filter_horizontal = ("groups", "user_permissions")
    search_fields = ("username", "email")
    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("username", "email", "password")}),
        (
            "Personal info",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "middle_name",
                    "avatar",
                    "phone_number",
                    "role",
                    "gender",
                    "birth_date",
                    "telegram_chat_id",
                    # "address",
                )
            },
        ),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "first_name",
                    "avatar",
                    "email",
                    "password1",
                    "password2",
                    "is_active",
                    "is_staff",
                ),
            },
        ),
    )


admin.site.register(Subscribe)


