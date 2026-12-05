from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase


User = get_user_model()


class AdminApiAccessTests(APITestCase):
    def setUp(self):
        self.staff_user = User.objects.create_user(
            username="club-admin",
            email="admin@example.test",
            password="Safe-test-password-123",
            is_staff=True,
        )
        self.regular_user = User.objects.create_user(
            username="club-member",
            email="member@example.test",
            password="Safe-test-password-123",
            is_staff=False,
        )

    def test_staff_can_obtain_admin_tokens(self):
        response = self.client.post(
            "/api/admin/auth/token/",
            {
                "username": "club-admin",
                "password": "Safe-test-password-123",
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)
        self.assertEqual(response.data["user"]["username"], "club-admin")

    def test_regular_user_cannot_obtain_admin_tokens(self):
        response = self.client.post(
            "/api/admin/auth/token/",
            {
                "username": "club-member",
                "password": "Safe-test-password-123",
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_dashboard_requires_staff_authentication(self):
        response = self.client.get("/api/admin/dashboard/")
        self.assertIn(
            response.status_code,
            (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN),
        )

    def test_staff_jwt_can_read_dashboard(self):
        token_response = self.client.post(
            "/api/admin/auth/token/",
            {
                "username": "club-admin",
                "password": "Safe-test-password-123",
            },
            format="json",
        )
        self.assertEqual(token_response.status_code, status.HTTP_200_OK)

        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {token_response.data['access']}"
        )
        response = self.client.get("/api/admin/dashboard/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("counts", response.data)

    def test_public_event_list_remains_readable(self):
        response = self.client.get("/api/events/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_anonymous_users_cannot_create_gallery_items(self):
        response = self.client.post(
            "/api/gallery/gallery/",
            {"title": "Unauthorised attempt", "category": "Workshop"},
            format="multipart",
        )
        self.assertIn(
            response.status_code,
            (status.HTTP_401_UNAUTHORIZED, status.HTTP_403_FORBIDDEN),
        )
