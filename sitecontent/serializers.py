from rest_framework import serializers

from .models import HomePageVideo, Project, ProjectImage


def media_url(instance, field_name):
    media = getattr(instance, field_name, None)
    if not media:
        return None
    try:
        return media.url
    except (AttributeError, ValueError):
        return None


class HomePageVideoSerializer(serializers.ModelSerializer):
    video_url = serializers.SerializerMethodField()
    poster_image_url = serializers.SerializerMethodField()

    class Meta:
        model = HomePageVideo
        fields = (
            "id",
            "title",
            "description",
            "placement",
            "video_url",
            "poster_image_url",
            "button_text",
            "button_url",
            "display_order",
            "created_at",
            "updated_at",
        )

    def get_video_url(self, obj):
        return media_url(obj, "video")

    def get_poster_image_url(self, obj):
        return media_url(obj, "poster_image")


class ProjectImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProjectImage
        fields = (
            "id",
            "image_url",
            "caption",
            "alt_text",
            "display_order",
            "uploaded_at",
        )

    def get_image_url(self, obj):
        return media_url(obj, "image")


class ProjectSerializer(serializers.ModelSerializer):
    cover_image_url = serializers.SerializerMethodField()
    video_url = serializers.SerializerMethodField()
    images = ProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = (
            "id",
            "title",
            "slug",
            "category",
            "summary",
            "description",
            "stage",
            "cover_image_url",
            "video_url",
            "technologies",
            "team_members",
            "project_lead",
            "outcome",
            "start_date",
            "completion_date",
            "demo_url",
            "source_code_url",
            "featured",
            "images",
            "display_order",
            "created_at",
            "updated_at",
        )

    def get_cover_image_url(self, obj):
        return media_url(obj, "cover_image")

    def get_video_url(self, obj):
        return media_url(obj, "video")
