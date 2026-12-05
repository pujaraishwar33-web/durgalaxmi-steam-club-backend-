from django.db.models import Q
from rest_framework import generics, viewsets
from rest_framework.permissions import AllowAny

from .models import HomePageVideo, Project
from .serializers import HomePageVideoSerializer, ProjectSerializer


class HomePageVideoListView(generics.ListAPIView):
    serializer_class = HomePageVideoSerializer
    permission_classes = (AllowAny,)

    def get_queryset(self):
        queryset = HomePageVideo.objects.filter(active=True).order_by(
            "display_order",
            "-created_at",
        )
        placement = self.request.query_params.get("placement")

        if placement:
            if placement not in {
                HomePageVideo.PLACEMENT_HERO,
                HomePageVideo.PLACEMENT_FEATURED,
            }:
                return queryset.none()
            queryset = queryset.filter(placement=placement)

            # The homepage uses one background video and up to two editorial slides.
            if placement == HomePageVideo.PLACEMENT_HERO:
                return queryset[:1]
            if placement == HomePageVideo.PLACEMENT_FEATURED:
                return queryset[:2]

        return queryset


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = (AllowAny,)
    lookup_field = "slug"

    def get_queryset(self):
        queryset = (
            Project.objects
            .filter(active=True)
            .prefetch_related("images")
            .order_by("-featured", "display_order", "-created_at")
        )

        category = self.request.query_params.get("category")
        stage = self.request.query_params.get("stage")
        featured = self.request.query_params.get("featured")
        search = self.request.query_params.get("search", "").strip()

        if category and category.lower() != "all":
            queryset = queryset.filter(category__iexact=category)

        if stage and stage.lower() != "all":
            queryset = queryset.filter(stage=stage)

        if featured == "true":
            queryset = queryset.filter(featured=True)

        if search:
            queryset = queryset.filter(
                Q(title__icontains=search)
                | Q(summary__icontains=search)
                | Q(description__icontains=search)
                | Q(category__icontains=search)
                | Q(technologies__icontains=search)
                | Q(team_members__icontains=search)
            )

        return queryset
