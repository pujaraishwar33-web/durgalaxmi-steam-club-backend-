from datetime import timedelta

from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Event


class EventAPITestCase(APITestCase):
    def setUp(self):
        self.event = Event.objects.create(
            title="National Robotics Workshop",
            slug="national-robotics-workshop",
            event_date=timezone.now() + timedelta(days=30),
            time="9:00 AM - 5:00 PM",
            location="STEAM Innovation Lab",
            category="Robotics",
            description="Robotics workshop.",
            featured=True,
            registration_open=True,
        )

    def test_event_list(self):
        response = self.client.get("/api/events/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], self.event.title)

    def test_upcoming_events(self):
        response = self.client.get("/api/events/upcoming/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_featured_event(self):
        response = self.client.get("/api/events/featured/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["title"], self.event.title)

    def test_category_filter(self):
        response = self.client.get("/api/events/?category=Robotics")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_past_events_exclude_upcoming_events(self):
        response = self.client.get("/api/events/past/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])
