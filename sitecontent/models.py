from cloudinary_storage.storage import VideoMediaCloudinaryStorage
from cloudinary.models import CloudinaryField
from django.db import models
from django.utils.text import slugify


class HomePageVideo(models.Model):
    PLACEMENT_HERO = "hero"
    PLACEMENT_FEATURED = "featured"
    PLACEMENT_CHOICES = [
        (PLACEMENT_HERO, "Homepage background video"),
        (PLACEMENT_FEATURED, "Featured video slide"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    placement = models.CharField(
        max_length=20,
        choices=PLACEMENT_CHOICES,
        default=PLACEMENT_HERO,
        db_index=True,
        help_text="Use Hero for the homepage background, or Featured for the video slides below the STEAM disciplines.",
    )
    video = models.FileField(
        storage=VideoMediaCloudinaryStorage(),
        upload_to="homepage/videos/",
    )
    poster_image = CloudinaryField(
        "poster image",
        folder="durgalaxmi/homepage/posters",
        blank=True,
        null=True,
    )
    button_text = models.CharField(max_length=80, blank=True)
    button_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first. The homepage uses the first active Hero video and the first two active Featured videos.",
    )
    active = models.BooleanField(default=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["placement", "display_order", "-created_at"]
        verbose_name = "homepage video"
        verbose_name_plural = "homepage videos"

    def __str__(self):
        return f"{self.get_placement_display()}: {self.title}"


class Project(models.Model):
    STAGE_NEW = "new"
    STAGE_IN_PROGRESS = "in_progress"
    STAGE_COMPLETED = "completed"
    STAGE_CHOICES = [
        (STAGE_NEW, "New project"),
        (STAGE_IN_PROGRESS, "In progress"),
        (STAGE_COMPLETED, "Completed"),
    ]

    title = models.CharField(max_length=240)
    slug = models.SlugField(max_length=260, unique=True, blank=True)
    category = models.CharField(
        max_length=100,
        default="Other",
        db_index=True,
        help_text="Examples: Robotics, AI, Coding, Engineering, Science, Research.",
    )
    summary = models.CharField(
        max_length=360,
        help_text="Short description used on project cards.",
    )
    description = models.TextField(
        blank=True,
        help_text="Full project description and what the team built or learned.",
    )
    stage = models.CharField(
        max_length=20,
        choices=STAGE_CHOICES,
        default=STAGE_NEW,
        db_index=True,
    )
    cover_image = CloudinaryField(
        "cover image",
        folder="durgalaxmi/projects",
        blank=True,
        null=True,
    )
    video = models.FileField(
        storage=VideoMediaCloudinaryStorage(),
        upload_to="projects/videos/",
        blank=True,
        null=True,
    )
    technologies = models.CharField(
        max_length=500,
        blank=True,
        help_text="Comma-separated tools or technologies, for example: Python, Arduino, React.",
    )
    team_members = models.CharField(
        max_length=500,
        blank=True,
        help_text="Optional comma-separated names of participating students.",
    )
    project_lead = models.CharField(max_length=150, blank=True)
    outcome = models.TextField(blank=True)
    start_date = models.DateField(blank=True, null=True)
    completion_date = models.DateField(blank=True, null=True)
    demo_url = models.URLField(blank=True)
    source_code_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False, db_index=True)
    active = models.BooleanField(default=True, db_index=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-featured", "display_order", "-created_at"]
        verbose_name = "project"
        verbose_name_plural = "projects"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or "project"
            candidate = base_slug
            suffix = 2
            while Project.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{suffix}"
                suffix += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="images",
    )
    image = CloudinaryField(
        "project image",
        folder="durgalaxmi/projects/gallery",
    )
    caption = models.CharField(max_length=200, blank=True)
    alt_text = models.CharField(max_length=255, blank=True)
    display_order = models.PositiveIntegerField(default=0)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["display_order", "-uploaded_at"]
        verbose_name = "project image"
        verbose_name_plural = "project images"

    def __str__(self):
        return self.caption or f"{self.project.title} image"
