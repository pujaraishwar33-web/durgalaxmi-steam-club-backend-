from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from admin_api.permissions import IsAdminOrReadOnly
from .models import Event, EventGallery, Testimonial
from .serializers import (
    EventSerializer,
    EventGallerySerializer,
    TestimonialSerializer,
)


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = (IsAdminOrReadOnly,)

    def get_queryset(self):
        queryset = Event.objects.all()

        # Public visitors continue to see active events only.
        # Staff administrators can also inspect inactive records.
        if not (
            self.request.user.is_authenticated
            and self.request.user.is_staff
        ):
            queryset = queryset.filter(active=True)

        queryset = queryset.prefetch_related("gallery", "testimonials")

        category = self.request.query_params.get("category")
        featured = self.request.query_params.get("featured")
        upcoming = self.request.query_params.get("upcoming")
        past = self.request.query_params.get("past")

        if category and category != "All":
            queryset = queryset.filter(category__iexact=category)

        if featured == "true":
            queryset = queryset.filter(featured=True)

        if upcoming == "true":
            from django.utils import timezone
            queryset = queryset.filter(event_date__gte=timezone.now())

        if past == "true":
            from django.utils import timezone
            queryset = queryset.filter(event_date__lt=timezone.now())

        return queryset

    @action(detail=False, methods=["get"], url_path="featured")
    def featured(self, request):
        event = (
            self.get_queryset()
            .filter(featured=True)
            .order_by("event_date")
            .first()
        )

        if not event:
            return Response(
                {"detail": "No featured event found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        return Response(self.get_serializer(event).data)

    @action(detail=False, methods=["get"], url_path="upcoming")
    def upcoming(self, request):
        from django.utils import timezone

        events = (
            self.get_queryset()
            .filter(event_date__gte=timezone.now())
            .order_by("event_date")
        )
        return Response(self.get_serializer(events, many=True).data)

    @action(detail=False, methods=["get"], url_path="past")
    def past(self, request):
        from django.utils import timezone

        events = (
            self.get_queryset()
            .filter(event_date__lt=timezone.now())
            .order_by("-event_date")
        )
        return Response(self.get_serializer(events, many=True).data)


class EventGalleryViewSet(viewsets.ModelViewSet):
    queryset = EventGallery.objects.all()
    serializer_class = EventGallerySerializer
    permission_classes = (IsAdminOrReadOnly,)

    def get_queryset(self):
        queryset = EventGallery.objects.select_related("event").all()
        event_id = self.request.query_params.get("event")

        if event_id:
            queryset = queryset.filter(event_id=event_id)

        return queryset


class TestimonialViewSet(viewsets.ModelViewSet):
    queryset = Testimonial.objects.all()
    serializer_class = TestimonialSerializer
    permission_classes = (IsAdminOrReadOnly,)

    def get_queryset(self):
        queryset = Testimonial.objects.select_related("event").all()

        # Keep inactive testimonials private from public visitors.
        if not (
            self.request.user.is_authenticated
            and self.request.user.is_staff
        ):
            queryset = queryset.filter(active=True)

        event_id = self.request.query_params.get("event")
        if event_id:
            queryset = queryset.filter(event_id=event_id)

        return queryset
