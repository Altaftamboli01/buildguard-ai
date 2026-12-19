from django.contrib import admin
from .models import Inspection


@admin.register(Inspection)
class InspectionAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'building',
        'inspector',
        'inspection_type',
        'inspection_date',
        'status',
        'created_at',
    )

    list_filter = (
        'inspection_type',
        'status',
        'inspection_date',
    )

    search_fields = (
        'building__name',
        'inspector__username',
        'observations',
    )

    ordering = ('-created_at',)
