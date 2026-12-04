from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    EventViewSet,
    EventGalleryViewSet,
    TestimonialViewSet,
)

router = DefaultRouter()

# Register fixed routes before the empty event prefix.
# Otherwise /gallery/ and /testimonials/ can be captured as event IDs.
router.register(
    r"gallery",
    EventGalleryViewSet,
    basename="event-gallery",
)

router.register(
    r"testimonials",
    TestimonialViewSet,
    basename="testimonial",
)

router.register(
    r"",
    EventViewSet,
    basename="event",
)

urlpatterns = [
    path("", include(router.urls)),
]
