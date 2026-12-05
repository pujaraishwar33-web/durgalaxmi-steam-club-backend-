from django.contrib import admin

from .models import HomePageVideo, Project, ProjectImage


@admin.register(HomePageVideo)
class HomePageVideoAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "placement",
        "display_order",
        "active",
        "updated_at",
    )
    list_filter = ("placement", "active")
    search_fields = ("title", "description")
    list_editable = ("display_order", "active")
    readonly_fields = ("created_at", "updated_at")
    ordering = ("placement", "display_order", "-created_at")
    fieldsets = (
        ("Video content", {
            "fields": ("title", "description", "placement", "video", "poster_image")
        }),
        ("Optional action", {
            "fields": ("button_text", "button_url")
        }),
        ("Display settings", {
            "fields": ("display_order", "active")
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ("image", "caption", "alt_text", "display_order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "stage",
        "featured",
        "active",
        "display_order",
        "updated_at",
    )
    list_filter = ("stage", "category", "featured", "active")
    search_fields = (
        "title",
        "summary",
        "description",
        "technologies",
        "team_members",
        "project_lead",
    )
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("stage", "featured", "active", "display_order")
    readonly_fields = ("created_at", "updated_at")
    inlines = (ProjectImageInline,)
    ordering = ("-featured", "display_order", "-created_at")
    fieldsets = (
        ("Project information", {
            "fields": (
                "title",
                "slug",
                "category",
                "summary",
                "description",
                "stage",
                "outcome",
            )
        }),
        ("Media", {
            "fields": ("cover_image", "video")
        }),
        ("Team and technology", {
            "fields": ("project_lead", "team_members", "technologies")
        }),
        ("Dates and links", {
            "fields": (
                "start_date",
                "completion_date",
                "demo_url",
                "source_code_url",
            )
        }),
        ("Publishing", {
            "fields": ("featured", "active", "display_order")
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ("project", "caption", "display_order", "uploaded_at")
    list_filter = ("project",)
    search_fields = ("project__title", "caption", "alt_text")
    ordering = ("project", "display_order", "-uploaded_at")
