# Generated for the Durgalaxmi STEAM Club team directory.
import cloudinary.models
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="TeamMember",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("section", models.CharField(choices=[("executive", "Executive Team"), ("advisory", "Advisory Committee")], db_index=True, default="executive", max_length=20)),
                ("full_name", models.CharField(max_length=150)),
                ("position", models.CharField(blank=True, help_text="Role shown for an executive team member.", max_length=150)),
                ("designation", models.CharField(blank=True, help_text="Designation shown for an advisory committee member.", max_length=150)),
                ("photo", cloudinary.models.CloudinaryField(blank=True, max_length=255, null=True, verbose_name="photo")),
                ("introduction", models.TextField(blank=True)),
                ("biography", models.TextField(blank=True)),
                ("facebook_url", models.URLField(blank=True)),
                ("tiktok_url", models.URLField(blank=True)),
                ("linkedin_url", models.URLField(blank=True)),
                ("github_url", models.URLField(blank=True)),
                ("instagram_url", models.URLField(blank=True)),
                ("website_url", models.URLField(blank=True)),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("display_order", models.PositiveIntegerField(default=0, help_text="Lower numbers appear first within each team section.")),
                ("active", models.BooleanField(default=True, help_text="Only active members are shown on the public website.")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "team member",
                "verbose_name_plural": "team members",
                "ordering": ["section", "display_order", "full_name"],
            },
        ),
    ]
