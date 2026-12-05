from django.utils.text import slugify
from rest_framework import serializers

from contact.models import Contact
from events.models import Event, EventGallery, Testimonial
from gallery.models import Gallery
from news.models import NewsArticle
from sitecontent.models import HomePageVideo, Project, ProjectImage
from team.models import TeamMember


class AdminGallerySerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Gallery
        fields = "__all__"

    def get_image_url(self, obj):
        if not obj.image:
            return None
        try:
            url = obj.image.url
        except (AttributeError, ValueError):
            return None
        return url.replace("http://", "https://", 1) if url.startswith("http://") else url


class AdminEventSerializer(serializers.ModelSerializer):
    is_past = serializers.ReadOnlyField()

    class Meta:
        model = Event
        fields = "__all__"

    def create(self, validated_data):
        # Events do not generate their slug in the model's save() method.
        # Generate a unique slug here so the React form can leave it blank.
        if not validated_data.get("slug"):
            base_slug = slugify(validated_data.get("title", "")) or "event"
            candidate = base_slug
            suffix = 2
            while Event.objects.filter(slug=candidate).exists():
                candidate = f"{base_slug}-{suffix}"
                suffix += 1
            validated_data["slug"] = candidate
        return super().create(validated_data)


class AdminEventGallerySerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = EventGallery
        fields = "__all__"

    def get_image_url(self, obj):
        if not obj.image:
            return None
        try:
            return obj.image.url
        except (AttributeError, ValueError):
            return None


class AdminTestimonialSerializer(serializers.ModelSerializer):
    avatar_url = serializers.SerializerMethodField()

    class Meta:
        model = Testimonial
        fields = "__all__"

    def get_avatar_url(self, obj):
        if not obj.avatar:
            return None
        try:
            return obj.avatar.url
        except (AttributeError, ValueError):
            return None


class AdminTeamMemberSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()

    class Meta:
        model = TeamMember
        fields = "__all__"

    def get_photo_url(self, obj):
        if not obj.photo:
            return None
        try:
            return obj.photo.url
        except (AttributeError, ValueError):
            return None


class AdminNewsArticleSerializer(serializers.ModelSerializer):
    cover_image_url = serializers.SerializerMethodField()

    class Meta:
        model = NewsArticle
        fields = "__all__"

    def get_cover_image_url(self, obj):
        if not obj.cover_image:
            return None
        try:
            return obj.cover_image.url
        except (AttributeError, ValueError):
            return None


class AdminHomePageVideoSerializer(serializers.ModelSerializer):
    video_url = serializers.SerializerMethodField()
    poster_image_url = serializers.SerializerMethodField()

    class Meta:
        model = HomePageVideo
        fields = "__all__"

    def get_video_url(self, obj):
        if not obj.video:
            return None
        try:
            return obj.video.url
        except (AttributeError, ValueError):
            return None

    def get_poster_image_url(self, obj):
        if not obj.poster_image:
            return None
        try:
            return obj.poster_image.url
        except (AttributeError, ValueError):
            return None


class AdminProjectImageSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProjectImage
        fields = "__all__"

    def get_image_url(self, obj):
        if not obj.image:
            return None
        try:
            return obj.image.url
        except (AttributeError, ValueError):
            return None


class AdminProjectSerializer(serializers.ModelSerializer):
    cover_image_url = serializers.SerializerMethodField()
    video_url = serializers.SerializerMethodField()
    images = AdminProjectImageSerializer(many=True, read_only=True)

    class Meta:
        model = Project
        fields = "__all__"

    def get_cover_image_url(self, obj):
        if not obj.cover_image:
            return None
        try:
            return obj.cover_image.url
        except (AttributeError, ValueError):
            return None

    def get_video_url(self, obj):
        if not obj.video:
            return None
        try:
            return obj.video.url
        except (AttributeError, ValueError):
            return None


class AdminContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = "__all__"
        read_only_fields = (
            "id",
            "name",
            "email",
            "subject",
            "message",
            "created_at",
        )
