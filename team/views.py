from rest_framework import filters, viewsets

from .models import TeamMember
from .serializers import TeamMemberSerializer


class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Public, read-only team directory.
    Create and edit member profiles through Django Admin.
    """

    serializer_class = TeamMemberSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["full_name", "position", "designation", "introduction", "biography"]
    ordering_fields = ["display_order", "full_name", "created_at"]
    ordering = ["section", "display_order", "full_name"]

    def get_queryset(self):
        queryset = TeamMember.objects.filter(active=True)

        section = self.request.query_params.get("section")
        if section in {
            TeamMember.SECTION_EXECUTIVE,
            TeamMember.SECTION_ADVISORY,
        }:
            queryset = queryset.filter(section=section)

        return queryset
