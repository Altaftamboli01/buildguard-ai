
from rest_framework import serializers
from .models import Building


class BuildingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Building

        fields = [
            'id',
            'name',
            'address',
            'city',
            'state',
            'postal_code',
            'building_type',
            'construction_year',
            'number_of_floors',
            'structural_material',
            'description',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'created_at',
            'updated_at',
        ]

    def validate_construction_year(self, value):
        from datetime import date

        if value > date.today().year:
            raise serializers.ValidationError(
                "Construction year cannot be in the future."
            )

        return value

    def validate_number_of_floors(self, value):
        if value < 1:
            raise serializers.ValidationError(
                "A building must have at least one floor."
            )

        return value
