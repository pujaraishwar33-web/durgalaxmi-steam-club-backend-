from django.utils import timezone
from rest_framework import filters, viewsets

from .models import NewsArticle
from .serializers import NewsArticleSerializer


class NewsArticleViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Public news API. Drafts and scheduled articles are never exposed.
    Manage articles in Django Admin.
    """

    serializer_class = NewsArticleSerializer
    lookup_field = "slug"
    lookup_url_kwarg = "slug"
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["title", "summary", "content", "category", "source_name"]
    ordering_fields = ["published_at", "created_at", "title"]
    ordering = ["-published_at", "-created_at"]

    def get_queryset(self):
        queryset = NewsArticle.objects.filter(
            status=NewsArticle.STATUS_PUBLISHED,
            published_at__lte=timezone.now(),
        )

        category = self.request.query_params.get("category")
        if category and category.lower() != "all":
            queryset = queryset.filter(category__iexact=category)

        featured = self.request.query_params.get("featured")
        if featured in {"true", "false"}:
            queryset = queryset.filter(featured=(featured == "true"))

        return queryset
