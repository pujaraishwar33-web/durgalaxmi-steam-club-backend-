from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from django.views.decorators.http import require_safe


@require_safe
def api_status(request):
    """Return a lightweight status response for the API root and health path."""
    return JsonResponse(
        {
            "status": "ok",
            "service": "Durgalaxmi STEAM Club API",
            "endpoints": {
                "admin": "/admin/",
                "admin_api": "/api/admin/",
                "events": "/api/events/",
                "event_gallery": "/api/events/gallery/",
                "testimonials": "/api/events/testimonials/",
                "team": "/api/team/members/",
                "news": "/api/news/articles/",
                "gallery": "/api/gallery/gallery/",
                "homepage_videos": "/api/homepage/videos/",
                "projects": "/api/projects/",
                "contact": "/api/contact/",
            },
        }
    )


urlpatterns = [
    path("", api_status, name="api-root"),
    path("health/", api_status, name="health-check"),
    path("admin/", admin.site.urls),

    # New staff-only management API; existing public API paths remain unchanged.
    path("api/admin/", include("admin_api.urls")),

    path("api/gallery/", include("gallery.urls")),
    path("api/contact/", include("contact.urls")),
    path("api/events/", include("events.urls")),
    path("api/team/", include("team.urls")),
    path("api/news/", include("news.urls")),
    path("api/", include("sitecontent.urls")),
]
