from cloudinary.models import CloudinaryField
from django.db import models


class TeamMember(models.Model):
    SECTION_EXECUTIVE = "executive"
    SECTION_ADVISORY = "advisory"

    SECTION_CHOICES = [
        (SECTION_EXECUTIVE, "Executive Team"),
        (SECTION_ADVISORY, "Advisory Committee"),
    ]

    section = models.CharField(
        max_length=20,
        choices=SECTION_CHOICES,
        default=SECTION_EXECUTIVE,
        db_index=True,
    )
    full_name = models.CharField(max_length=150)
    position = models.CharField(
        max_length=150,
        blank=True,
        help_text="Role shown for an executive team member.",
    )
    designation = models.CharField(
        max_length=150,
        blank=True,
        help_text="Designation shown for an advisory committee member.",
    )
    photo = CloudinaryField(
        "photo",
        folder="durgalaxmi/team",
        blank=True,
        null=True,
    )
    introduction = models.TextField(blank=True)
    biography = models.TextField(blank=True)

    facebook_url = models.URLField(blank=True)
    tiktok_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    email = models.EmailField(blank=True)

    display_order = models.PositiveIntegerField(
        default=0,
        help_text="Lower numbers appear first within each team section.",
    )
    active = models.BooleanField(
        default=True,
        help_text="Only active members are shown on the public website.",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["section", "display_order", "full_name"]
        verbose_name = "team member"
        verbose_name_plural = "team members"

    def __str__(self):
        role = self.position or self.designation or self.get_section_display()
        return f"{self.full_name} — {role}"
