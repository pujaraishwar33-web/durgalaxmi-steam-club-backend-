from django.contrib import admin

from .models import NewsArticle


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "featured",
        "published_at",
        "updated_at",
    )
    list_filter = ("status", "category", "featured", "published_at")
    search_fields = ("title", "summary", "content", "source_name")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("status", "featured")
    readonly_fields = ("created_at", "updated_at")
    date_hierarchy = "published_at"
    ordering = ("-published_at", "-created_at")

    fieldsets = (
        ("Article", {
            "fields": (
                "title",
                "slug",
                "category",
                "summary",
                "content",
            )
        }),
        ("Media and source", {
            "fields": (
                "cover_image",
                "image_alt",
                "source_name",
                "source_url",
            )
        }),
        ("Publishing", {
            "fields": (
                "status",
                "featured",
                "published_at",
            )
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
