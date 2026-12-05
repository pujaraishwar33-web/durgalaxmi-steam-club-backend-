# Initial Website Content models for homepage videos and student projects.
import cloudinary.models
import cloudinary_storage.storage
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="HomePageVideo",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200)),
                ("description", models.TextField(blank=True)),
                ("placement", models.CharField(choices=[("hero", "Homepage background video"), ("featured", "Featured video slide")], db_index=True, default="hero", help_text="Use Hero for the homepage background, or Featured for the video slides below the STEAM disciplines.", max_length=20)),
                ("video", models.FileField(storage=cloudinary_storage.storage.VideoMediaCloudinaryStorage(), upload_to="homepage/videos/")),
                ("poster_image", cloudinary.models.CloudinaryField(blank=True, folder="durgalaxmi/homepage/posters", max_length=255, null=True, verbose_name="poster image")),
                ("button_text", models.CharField(blank=True, max_length=80)),
                ("button_url", models.URLField(blank=True)),
                ("display_order", models.PositiveIntegerField(default=0, help_text="Lower numbers appear first. The homepage uses the first active Hero video and the first two active Featured videos.")),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "homepage video",
                "verbose_name_plural": "homepage videos",
                "ordering": ["placement", "display_order", "-created_at"],
            },
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=240)),
                ("slug", models.SlugField(blank=True, max_length=260, unique=True)),
                ("category", models.CharField(db_index=True, default="Other", help_text="Examples: Robotics, AI, Coding, Engineering, Science, Research.", max_length=100)),
                ("summary", models.CharField(help_text="Short description used on project cards.", max_length=360)),
                ("description", models.TextField(blank=True, help_text="Full project description and what the team built or learned.")),
                ("stage", models.CharField(choices=[("new", "New project"), ("in_progress", "In progress"), ("completed", "Completed")], db_index=True, default="new", max_length=20)),
                ("cover_image", cloudinary.models.CloudinaryField(blank=True, folder="durgalaxmi/projects", max_length=255, null=True, verbose_name="cover image")),
                ("video", models.FileField(blank=True, null=True, storage=cloudinary_storage.storage.VideoMediaCloudinaryStorage(), upload_to="projects/videos/")),
                ("technologies", models.CharField(blank=True, help_text="Comma-separated tools or technologies, for example: Python, Arduino, React.", max_length=500)),
                ("team_members", models.CharField(blank=True, help_text="Optional comma-separated names of participating students.", max_length=500)),
                ("project_lead", models.CharField(blank=True, max_length=150)),
                ("outcome", models.TextField(blank=True)),
                ("start_date", models.DateField(blank=True, null=True)),
                ("completion_date", models.DateField(blank=True, null=True)),
                ("demo_url", models.URLField(blank=True)),
                ("source_code_url", models.URLField(blank=True)),
                ("featured", models.BooleanField(db_index=True, default=False)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("display_order", models.PositiveIntegerField(default=0)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "project",
                "verbose_name_plural": "projects",
                "ordering": ["-featured", "display_order", "-created_at"],
            },
        ),
        migrations.CreateModel(
            name="ProjectImage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("image", cloudinary.models.CloudinaryField(folder="durgalaxmi/projects/gallery", max_length=255, verbose_name="project image")),
                ("caption", models.CharField(blank=True, max_length=200)),
                ("alt_text", models.CharField(blank=True, max_length=255)),
                ("display_order", models.PositiveIntegerField(default=0)),
                ("uploaded_at", models.DateTimeField(auto_now_add=True)),
                ("project", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="images", to="sitecontent.project")),
            ],
            options={
                "verbose_name": "project image",
                "verbose_name_plural": "project images",
                "ordering": ["display_order", "-uploaded_at"],
            },
        ),
    ]
