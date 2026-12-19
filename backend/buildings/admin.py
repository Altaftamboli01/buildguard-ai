
from django.contrib import admin
from .models import Building, BuildingMembership


@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'owner',
        'building_type',
        'city',
        'construction_year',
        'number_of_floors',
    )
    list_filter = ('building_type', 'structural_material', 'city')
    search_fields = ('name', 'city', 'owner__username', 'owner__email')
    ordering = ('-created_at',)


@admin.register(BuildingMembership)
class BuildingMembershipAdmin(admin.ModelAdmin):
    list_display = (
        'building',
        'user',
        'role',
        'status',
        'assigned_at',
    )
    list_filter = ('role', 'status')
    search_fields = (
        'building__name',
        'user__username',
        'user__email',
    )
    ordering = ('-assigned_at',)
