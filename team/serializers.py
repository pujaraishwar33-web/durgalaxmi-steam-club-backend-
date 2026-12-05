from rest_framework import serializers

from .models import TeamMember


class TeamMemberSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()
    social_links = serializers.SerializerMethodField()

    class Meta:
        model = TeamMember
        fields = [
            "id",
            "section",
            "full_name",
            "position",
            "designation",
            "photo_url",
            "introduction",
            "biography",
            "social_links",
            "display_order",
        ]

    def get_photo_url(self, obj):
        if not obj.photo:
            return None

        try:
            url = obj.photo.url
        except (AttributeError, ValueError):
            return None

        if url.startswith("http://"):
            return url.replace("http://", "https://", 1)

        request = self.context.get("request")
        if request and url.startswith("/"):
            return request.build_absolute_uri(url)

        return url

    def get_social_links(self, obj):
        links = {
            "facebook": obj.facebook_url,
            "tiktok": obj.tiktok_url,
            "linkedin": obj.linkedin_url,
            "github": obj.github_url,
            "instagram": obj.instagram_url,
            "website": obj.website_url,
            "email": obj.email,
        }
        return {key: value for key, value in links.items() if value}
