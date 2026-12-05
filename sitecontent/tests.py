from rest_framework import status
from rest_framework.test import APITestCase

from .models import HomePageVideo, Project


class HomePageVideoApiTests(APITestCase):
    def setUp(self):
        self.hero_first = HomePageVideo.objects.create(
            title="Homepage hero",
            placement=HomePageVideo.PLACEMENT_HERO,
            video="homepage/videos/hero-one.mp4",
            display_order=1,
            active=True,
        )
        HomePageVideo.objects.create(
            title="Second hero should not be returned",
            placement=HomePageVideo.PLACEMENT_HERO,
            video="homepage/videos/hero-two.mp4",
            display_order=2,
            active=True,
        )
        HomePageVideo.objects.create(
            title="Featured slide 1",
            placement=HomePageVideo.PLACEMENT_FEATURED,
            video="homepage/videos/slide-one.mp4",
            display_order=1,
            active=True,
        )
        HomePageVideo.objects.create(
            title="Featured slide 2",
            placement=HomePageVideo.PLACEMENT_FEATURED,
            video="homepage/videos/slide-two.mp4",
            display_order=2,
            active=True,
        )
        HomePageVideo.objects.create(
            title="Inactive hero",
            placement=HomePageVideo.PLACEMENT_HERO,
            video="homepage/videos/inactive.mp4",
            display_order=0,
            active=False,
        )

    def test_hero_endpoint_returns_only_first_active_hero(self):
        response = self.client.get("/api/homepage/videos/?placement=hero")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], self.hero_first.title)

    def test_featured_endpoint_returns_at_most_two_active_slides(self):
        response = self.client.get("/api/homepage/videos/?placement=featured")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    def test_invalid_placement_returns_empty_list(self):
        response = self.client.get("/api/homepage/videos/?placement=unknown")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])


class PublicProjectsApiTests(APITestCase):
    def setUp(self):
        self.project = Project.objects.create(
            title="Arduino Smart Irrigation",
            category="Robotics",
            summary="A student-built smart irrigation prototype.",
            description="A longer project description.",
            stage=Project.STAGE_IN_PROGRESS,
            technologies="Arduino, Soil Moisture Sensor",
            featured=True,
            active=True,
        )
        Project.objects.create(
            title="Draft hidden project",
            category="AI",
            summary="This project is inactive.",
            active=False,
        )

    def test_project_list_returns_only_active_projects(self):
        response = self.client.get("/api/projects/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["slug"], self.project.slug)

    def test_project_detail_uses_slug(self):
        response = self.client.get(f"/api/projects/{self.project.slug}/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], self.project.title)

    def test_project_filter_and_search(self):
        response = self.client.get("/api/projects/?category=Robotics&search=irrigation")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
