from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenBlacklistView, TokenRefreshView

from .views import (
    AdminContactViewSet,
    AdminDashboardView,
    AdminEventGalleryViewSet,
    AdminEventViewSet,
    AdminGalleryViewSet,
    AdminHomePageVideoViewSet,
    AdminMeView,
    AdminNewsArticleViewSet,
    AdminProjectImageViewSet,
    AdminProjectViewSet,
    AdminTeamMemberViewSet,
    AdminTestimonialViewSet,
    AdminTokenObtainPairView,
)

router = DefaultRouter()
router.register("gallery", AdminGalleryViewSet, basename="admin-gallery")
router.register("events", AdminEventViewSet, basename="admin-events")
router.register("event-gallery", AdminEventGalleryViewSet, basename="admin-event-gallery")
router.register("testimonials", AdminTestimonialViewSet, basename="admin-testimonials")
router.register("team", AdminTeamMemberViewSet, basename="admin-team")
router.register("news", AdminNewsArticleViewSet, basename="admin-news")
router.register("homepage-videos", AdminHomePageVideoViewSet, basename="admin-homepage-videos")
router.register("projects", AdminProjectViewSet, basename="admin-projects")
router.register("project-images", AdminProjectImageViewSet, basename="admin-project-images")
router.register("messages", AdminContactViewSet, basename="admin-messages")

urlpatterns = [
    path("auth/token/", AdminTokenObtainPairView.as_view(), name="admin-token"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="admin-token-refresh"),
    path("auth/logout/", TokenBlacklistView.as_view(), name="admin-token-logout"),
    path("me/", AdminMeView.as_view(), name="admin-me"),
    path("dashboard/", AdminDashboardView.as_view(), name="admin-dashboard"),
    path("", include(router.urls)),
]
