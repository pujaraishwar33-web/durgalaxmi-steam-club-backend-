from django.contrib import admin

from .models import TeamMember


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "section",
        "position",
        "designation",
        "display_order",
        "active",
        "updated_at",
    )
    list_filter = ("section", "active")
    search_fields = (
        "full_name",
        "position",
        "designation",
        "introduction",
        "biography",
    )
    list_editable = ("display_order", "active")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("section", "display_order", "full_name")

    fieldsets = (
        ("Profile", {
            "fields": (
                "section",
                "full_name",
                "position",
                "designation",
                "photo",
                "introduction",
                "biography",
            )
        }),
        ("Social links", {
            "fields": (
                "facebook_url",
                "tiktok_url",
                "linkedin_url",
                "github_url",
                "instagram_url",
                "website_url",
                "email",
            ),
            "classes": ("collapse",),
        }),
        ("Website display", {
            "fields": ("display_order", "active"),
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
