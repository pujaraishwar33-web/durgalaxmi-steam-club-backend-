from rest_framework import serializers

from .models import NewsArticle


class NewsArticleSerializer(serializers.ModelSerializer):
    cover_image_url = serializers.SerializerMethodField()

    class Meta:
        model = NewsArticle
        fields = [
            "id",
            "slug",
            "title",
            "category",
            "summary",
            "content",
            "cover_image_url",
            "image_alt",
            "source_name",
            "source_url",
            "featured",
            "published_at",
            "created_at",
            "updated_at",
        ]

    def get_cover_image_url(self, obj):
        if not obj.cover_image:
            return None

        try:
            url = obj.cover_image.url
        except (AttributeError, ValueError):
            return None

        if url.startswith("http://"):
            return url.replace("http://", "https://", 1)

        request = self.context.get("request")
        if request and url.startswith("/"):
            return request.build_absolute_uri(url)

        return url
