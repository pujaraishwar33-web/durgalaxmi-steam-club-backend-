# Generated for the Durgalaxmi STEAM Club news publishing system.
import cloudinary.models
import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="NewsArticle",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=255)),
                ("slug", models.SlugField(blank=True, max_length=280, unique=True)),
                ("category", models.CharField(choices=[("Announcement", "Announcement"), ("Achievement", "Achievement"), ("Media Coverage", "Media Coverage"), ("Competition", "Competition"), ("Workshop", "Workshop"), ("Project", "Project"), ("Other", "Other")], db_index=True, default="Announcement", max_length=50)),
                ("summary", models.TextField(blank=True, help_text="A short introduction used on the news listing page.")),
                ("content", models.TextField()),
                ("cover_image", cloudinary.models.CloudinaryField(blank=True, max_length=255, null=True, verbose_name="cover image")),
                ("image_alt", models.CharField(blank=True, max_length=255)),
                ("source_name", models.CharField(blank=True, help_text="Optional publisher, newspaper, partner, or source label.", max_length=150)),
                ("source_url", models.URLField(blank=True)),
                ("featured", models.BooleanField(default=False)),
                ("status", models.CharField(choices=[("draft", "Draft"), ("published", "Published"), ("archived", "Archived")], db_index=True, default="draft", max_length=20)),
                ("published_at", models.DateTimeField(db_index=True, default=django.utils.timezone.now)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "news article",
                "verbose_name_plural": "news articles",
                "ordering": ["-published_at", "-created_at"],
            },
        ),
    ]
