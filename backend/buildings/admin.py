from django.contrib import admin
from .models import Building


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

    list_filter = (
        'building_type',
        'structural_material',
        'city',
    )

    search_fields = (
        'name',
        'city',
        'owner__username',
        'owner__email',
    )

    ordering = ('-created_at',)
