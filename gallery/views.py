from rest_framework import viewsets
from rest_framework.parsers import (
    MultiPartParser,
    FormParser,
)

from admin_api.permissions import IsAdminOrReadOnly
from .models import Gallery
from .serializers import GallerySerializer


class GalleryViewSet(viewsets.ModelViewSet):
    queryset = Gallery.objects.all().order_by("-uploaded_at")
    serializer_class = GallerySerializer
    permission_classes = (IsAdminOrReadOnly,)
    parser_classes = (
        MultiPartParser,
        FormParser,
    )
