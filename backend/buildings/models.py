from django.db import models
from django.conf import settings


class Building(models.Model):

    class BuildingType(models.TextChoices):
        RESIDENTIAL = 'RESIDENTIAL', 'Residential'
        COMMERCIAL = 'COMMERCIAL', 'Commercial'
        INDUSTRIAL = 'INDUSTRIAL', 'Industrial'
        INSTITUTIONAL = 'INSTITUTIONAL', 'Institutional'

    class Material(models.TextChoices):
        RCC = 'RCC', 'Reinforced Cement Concrete'
        STEEL = 'STEEL', 'Steel'
        BRICK = 'BRICK', 'Brick Masonry'
        STONE = 'STONE', 'Stone Masonry'
        OTHER = 'OTHER', 'Other'

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='owned_buildings'
    )

    name = models.CharField(max_length=150)

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    postal_code = models.CharField(max_length=10)

    building_type = models.CharField(
        max_length=20,
        choices=BuildingType.choices
    )

    construction_year = models.PositiveIntegerField()

    number_of_floors = models.PositiveIntegerField()

    structural_material = models.CharField(
        max_length=20,
        choices=Material.choices
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name



class BuildingMembership(models.Model):

    class MembershipRole(models.TextChoices):
        INSPECTOR = 'INSPECTOR', 'Inspector'
        CONTRACTOR = 'CONTRACTOR', 'Contractor'

    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE', 'Active'
        INACTIVE = 'INACTIVE', 'Inactive'

    building = models.ForeignKey(
        Building,
        on_delete=models.CASCADE,
        related_name='memberships'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='building_memberships'
    )

    role = models.CharField(
        max_length=20,
        choices=MembershipRole.choices
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['building', 'user'],
                name='unique_building_member'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.building.name}"

