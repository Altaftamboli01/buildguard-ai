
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





from accounts.models import User
from .models import BuildingMembership


class BuildingMembershipSerializer(serializers.ModelSerializer):

    class Meta:
        model = BuildingMembership
        fields = [
            'id',
            'building',
            'user',
            'role',
            'status',
            'assigned_at',
        ]
        read_only_fields = ['id', 'assigned_at']

    def validate(self, attrs):
        user = attrs['user']
        role = attrs['role']

        if not user.is_active:
            raise serializers.ValidationError(
                "This user account is inactive."
            )

        if user.approval_status != User.ApprovalStatus.APPROVED:
            raise serializers.ValidationError(
                "This user is not approved."
            )

        if user.role != role:
            raise serializers.ValidationError(
                "Assignment role does not match the user's actual role."
            )

        return attrs

