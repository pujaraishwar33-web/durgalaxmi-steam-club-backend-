from datetime import timedelta

from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import NewsArticle


class PublicNewsApiTests(APITestCase):
    def setUp(self):
        now = timezone.now()
        self.published = NewsArticle.objects.create(
            title="Published club update",
            slug="published-club-update",
            category="Announcement",
            summary="A public update.",
            content="Full article content.",
            status=NewsArticle.STATUS_PUBLISHED,
            published_at=now - timedelta(hours=1),
        )
        NewsArticle.objects.create(
            title="Draft club update",
            slug="draft-club-update",
            content="This must remain private.",
            status=NewsArticle.STATUS_DRAFT,
            published_at=now - timedelta(hours=1),
        )
        NewsArticle.objects.create(
            title="Scheduled club update",
            slug="scheduled-club-update",
            content="This is not published yet.",
            status=NewsArticle.STATUS_PUBLISHED,
            published_at=now + timedelta(days=1),
        )

    def test_public_list_only_returns_published_articles(self):
        response = self.client.get("/api/news/articles/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["slug"], self.published.slug)

    def test_public_detail_returns_published_article(self):
        response = self.client.get(
            f"/api/news/articles/{self.published.slug}/"
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], self.published.title)

    def test_draft_detail_is_not_public(self):
        response = self.client.get("/api/news/articles/draft-club-update/")

        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
