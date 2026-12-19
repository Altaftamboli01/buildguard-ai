
from django.db import models
from django.conf import settings
from buildings.models import Building


class Inspection(models.Model):

    class InspectionType(models.TextChoices):
        ROUTINE = 'ROUTINE', 'Routine'
        STRUCTURAL = 'STRUCTURAL', 'Structural'
        MAINTENANCE = 'MAINTENANCE', 'Maintenance'
        EMERGENCY = 'EMERGENCY', 'Emergency'

    class Status(models.TextChoices):
        SCHEDULED = 'SCHEDULED', 'Scheduled'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'

    building = models.ForeignKey(
        Building,
        on_delete=models.PROTECT,
        related_name='inspections'
    )

    inspector = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='assigned_inspections'
    )

    inspection_type = models.CharField(
        max_length=20,
        choices=InspectionType.choices
    )

    inspection_date = models.DateField()

    observations = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.SCHEDULED
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.building.name} - {self.inspection_type}"
