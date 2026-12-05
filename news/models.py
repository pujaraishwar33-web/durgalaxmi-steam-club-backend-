from cloudinary.models import CloudinaryField
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


class NewsArticle(models.Model):
    CATEGORY_CHOICES = [
        ("Announcement", "Announcement"),
        ("Achievement", "Achievement"),
        ("Media Coverage", "Media Coverage"),
        ("Competition", "Competition"),
        ("Workshop", "Workshop"),
        ("Project", "Project"),
        ("Other", "Other"),
    ]

    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_ARCHIVED = "archived"
    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_PUBLISHED, "Published"),
        (STATUS_ARCHIVED, "Archived"),
    ]

    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=280, unique=True, blank=True)
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default="Announcement",
        db_index=True,
    )
    summary = models.TextField(
        blank=True,
        help_text="A short introduction used on the news listing page.",
    )
    content = models.TextField()
    cover_image = CloudinaryField(
        "cover image",
        folder="durgalaxmi/news",
        blank=True,
        null=True,
    )
    image_alt = models.CharField(max_length=255, blank=True)
    source_name = models.CharField(
        max_length=150,
        blank=True,
        help_text="Optional publisher, newspaper, partner, or source label.",
    )
    source_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_DRAFT,
        db_index=True,
    )
    published_at = models.DateTimeField(default=timezone.now, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-published_at", "-created_at"]
        verbose_name = "news article"
        verbose_name_plural = "news articles"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "news"
            candidate = base_slug
            suffix = 2
            while NewsArticle.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{suffix}"
                suffix += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def is_published(self):
        return self.status == self.STATUS_PUBLISHED and self.published_at <= timezone.now()
