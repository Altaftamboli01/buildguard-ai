
from datetime import date

from django.test import TestCase
from rest_framework.test import APIClient

from accounts.models import User
from buildings.models import Building, BuildingMembership
from .models import Inspection


class InspectionAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.owner = User.objects.create_user(
            username="test_owner",
            email="owner@test.com",
            password="TestPassword123!",
            role=User.Role.BUILDING_OWNER,
            approval_status=User.ApprovalStatus.APPROVED
        )

        self.inspector = User.objects.create_user(
            username="test_inspector",
            email="inspector@test.com",
            password="TestPassword123!",
            role=User.Role.INSPECTOR,
            approval_status=User.ApprovalStatus.APPROVED
        )

        self.building = Building.objects.create(
            owner=self.owner,
            name="Test Building",
            address="Test Address",
            city="Pune",
            state="Maharashtra",
            postal_code="411001",
            building_type="RESIDENTIAL",
            construction_year=2020,
            number_of_floors=3,
            structural_material="RCC"
        )

        BuildingMembership.objects.create(
            building=self.building,
            user=self.inspector,
            role="INSPECTOR",
            status="ACTIVE"
        )

        self.inspection = Inspection.objects.create(
            building=self.building,
            inspector=self.inspector,
            inspection_type="ROUTINE",
            inspection_date=date.today(),
            status="SCHEDULED"
        )

    def test_owner_can_view_inspections(self):
        self.client.force_authenticate(user=self.owner)

        response = self.client.get(
            "/api/inspections/list/"
        )

        self.assertEqual(response.status_code, 200)

    def test_inspector_can_view_assigned_inspection(self):
        self.client.force_authenticate(user=self.inspector)

        response = self.client.get(
            f"/api/inspections/{self.inspection.id}/"
        )

        self.assertEqual(response.status_code, 200)

    def test_inspector_can_start_inspection(self):
        self.client.force_authenticate(user=self.inspector)

        response = self.client.patch(
            f"/api/inspections/{self.inspection.id}/status/",
            {"status": "IN_PROGRESS"},
            format="json"
        )

        self.assertEqual(response.status_code, 200)

        self.inspection.refresh_from_db()

        self.assertEqual(
            self.inspection.status,
            "IN_PROGRESS"
        )

    def test_invalid_status_transition_is_rejected(self):
        self.client.force_authenticate(user=self.inspector)

        response = self.client.patch(
            f"/api/inspections/{self.inspection.id}/status/",
            {"status": "COMPLETED"},
            format="json"
        )

        self.assertEqual(response.status_code, 400)

    def test_filter_by_status(self):
        self.client.force_authenticate(user=self.owner)

        response = self.client.get(
            "/api/inspections/list/?status=SCHEDULED"
        )

        self.assertEqual(response.status_code, 200)

    def test_building_history(self):
        self.client.force_authenticate(user=self.owner)

        response = self.client.get(
            f"/api/inspections/building/{self.building.id}/history/"
        )

        self.assertEqual(response.status_code, 200)

    def test_completed_inspection_cannot_be_edited(self):
        self.inspection.status = Inspection.Status.COMPLETED
        self.inspection.save()

        self.client.force_authenticate(user=self.owner)

        response = self.client.patch(
            f"/api/inspections/{self.inspection.id}/update/",
            {"inspection_type": "STRUCTURAL"},
            format="json"
        )

        self.assertEqual(response.status_code, 400)
