from rest_framework import status
from rest_framework.test import APITestCase

from .models import TeamMember


class PublicTeamApiTests(APITestCase):
    def setUp(self):
        self.executive = TeamMember.objects.create(
            section=TeamMember.SECTION_EXECUTIVE,
            full_name="Test Executive",
            position="President",
            active=True,
        )
        TeamMember.objects.create(
            section=TeamMember.SECTION_ADVISORY,
            full_name="Test Advisor",
            designation="Club Advisor",
            active=True,
        )
        TeamMember.objects.create(
            section=TeamMember.SECTION_EXECUTIVE,
            full_name="Hidden Member",
            position="Volunteer",
            active=False,
        )

    def test_public_roster_only_returns_active_members(self):
        response = self.client.get("/api/team/members/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        self.assertEqual(
            {member["full_name"] for member in response.data},
            {"Test Executive", "Test Advisor"},
        )

    def test_team_roster_can_be_filtered_by_section(self):
        response = self.client.get("/api/team/members/?section=executive")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["full_name"], self.executive.full_name)
