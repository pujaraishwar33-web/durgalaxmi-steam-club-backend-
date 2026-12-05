from django.utils import timezone
from rest_framework import filters, parsers, viewsets
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework.views import APIView
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

from contact.models import Contact
from events.models import Event, EventGallery, Testimonial
from gallery.models import Gallery
from news.models import NewsArticle
from sitecontent.models import HomePageVideo, Project, ProjectImage
from team.models import TeamMember

from .serializers import (
    AdminContactSerializer,
    AdminEventGallerySerializer,
    AdminEventSerializer,
    AdminGallerySerializer,
    AdminHomePageVideoSerializer,
    AdminNewsArticleSerializer,
    AdminProjectImageSerializer,
    AdminProjectSerializer,
    AdminTeamMemberSerializer,
    AdminTestimonialSerializer,
)


class AdminTokenObtainPairSerializer(TokenObtainPairSerializer):
    """Issue JWTs only to active Django staff accounts."""

    default_error_messages = {
        "no_active_account": "Invalid administrator username or password."
    }

    def validate(self, attrs):
        data = super().validate(attrs)
        if not self.user.is_staff:
            from rest_framework.exceptions import AuthenticationFailed
            raise AuthenticationFailed(
                "This account is not authorized for administration."
            )
        data["user"] = {
            "id": self.user.pk,
            "username": self.user.get_username(),
            "email": self.user.email,
            "is_superuser": self.user.is_superuser,
        }
        return data


class AdminLoginThrottle(AnonRateThrottle):
    scope = "admin_login"


class AdminTokenObtainPairView(TokenObtainPairView):
    serializer_class = AdminTokenObtainPairSerializer
    permission_classes = (AllowAny,)
    throttle_classes = (AdminLoginThrottle,)


class AdminMeView(APIView):
    permission_classes = (IsAdminUser,)

    def get(self, request):
        return Response({
            "id": request.user.pk,
            "username": request.user.get_username(),
            "email": request.user.email,
            "is_superuser": request.user.is_superuser,
        })


class AdminDashboardView(APIView):
    permission_classes = (IsAdminUser,)

    def get(self, request):
        now = timezone.now()
        recent_messages = Contact.objects.order_by("-created_at")[:5]
        recent_events = Event.objects.order_by("-created_at")[:5]

        return Response({
            "counts": {
                "events": Event.objects.count(),
                "upcoming_events": Event.objects.filter(event_date__gte=now).count(),
                "gallery_items": Gallery.objects.count(),
                "team_members": TeamMember.objects.count(),
                "published_news": NewsArticle.objects.filter(
                    status=NewsArticle.STATUS_PUBLISHED,
                    published_at__lte=now,
                ).count(),
                "draft_news": NewsArticle.objects.filter(
                    status=NewsArticle.STATUS_DRAFT,
                ).count(),
                "projects": Project.objects.count(),
                "homepage_videos": HomePageVideo.objects.count(),
                "messages": Contact.objects.count(),
            },
            "recent_events": [
                {
                    "id": item.pk,
                    "title": item.title,
                    "event_date": item.event_date,
                    "active": item.active,
                }
                for item in recent_events
            ],
            "recent_messages": [
                {
                    "id": item.pk,
                    "name": item.name,
                    "email": item.email,
                    "subject": item.subject,
                    "created_at": item.created_at,
                }
                for item in recent_messages
            ],
        })


class AdminPagination(PageNumberPagination):
    page_size = 25
    page_size_query_param = "page_size"
    max_page_size = 100


class AdminModelViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAdminUser,)
    parser_classes = (
        parsers.JSONParser,
        parsers.MultiPartParser,
        parsers.FormParser,
    )
    pagination_class = AdminPagination
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)


class AdminGalleryViewSet(AdminModelViewSet):
    queryset = Gallery.objects.all().order_by("-uploaded_at")
    serializer_class = AdminGallerySerializer
    search_fields = ("title", "description", "category")
    ordering_fields = ("uploaded_at", "title", "category")


class AdminEventViewSet(AdminModelViewSet):
    queryset = Event.objects.all().prefetch_related("gallery", "testimonials")
    serializer_class = AdminEventSerializer
    search_fields = ("title", "description", "location", "category")
    ordering_fields = ("event_date", "created_at", "title")


class AdminEventGalleryViewSet(AdminModelViewSet):
    queryset = EventGallery.objects.select_related("event").all()
    serializer_class = AdminEventGallerySerializer
    search_fields = ("event__title", "alt")
    ordering_fields = ("created_at",)


class AdminTestimonialViewSet(AdminModelViewSet):
    queryset = Testimonial.objects.select_related("event").all()
    serializer_class = AdminTestimonialSerializer
    search_fields = ("name", "role", "comment")
    ordering_fields = ("created_at", "name")


class AdminTeamMemberViewSet(AdminModelViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = AdminTeamMemberSerializer
    search_fields = ("full_name", "position", "designation", "email")
    ordering_fields = ("display_order", "full_name", "created_at")


class AdminNewsArticleViewSet(AdminModelViewSet):
    queryset = NewsArticle.objects.all()
    serializer_class = AdminNewsArticleSerializer
    search_fields = ("title", "summary", "content", "category", "source_name")
    ordering_fields = ("published_at", "created_at", "title")


class AdminHomePageVideoViewSet(AdminModelViewSet):
    queryset = HomePageVideo.objects.all()
    serializer_class = AdminHomePageVideoSerializer
    search_fields = ("title", "description")
    ordering_fields = ("display_order", "created_at", "title")


class AdminProjectViewSet(AdminModelViewSet):
    queryset = Project.objects.all().prefetch_related("images")
    serializer_class = AdminProjectSerializer
    search_fields = ("title", "summary", "description", "category", "technologies")
    ordering_fields = ("display_order", "created_at", "title")


class AdminProjectImageViewSet(AdminModelViewSet):
    queryset = ProjectImage.objects.select_related("project").all()
    serializer_class = AdminProjectImageSerializer
    search_fields = ("project__title", "caption", "alt_text")
    ordering_fields = ("display_order", "uploaded_at")


class AdminContactViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = (IsAdminUser,)
    queryset = Contact.objects.all().order_by("-created_at")
    serializer_class = AdminContactSerializer
    pagination_class = AdminPagination
    filter_backends = (filters.SearchFilter, filters.OrderingFilter)
    search_fields = ("name", "email", "subject", "message")
    ordering_fields = ("created_at", "name")
