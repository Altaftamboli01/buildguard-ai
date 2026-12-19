from rest_framework import serializers
from .models import Inspection
from accounts.models import User


class InspectionSerializer(serializers.ModelSerializer):

    class Meta:
        model = Inspection
        fields = [
            'id',
            'building',
            'inspector',
            'inspection_type',
            'inspection_date',
            'observations',
            'status',
            'created_at',
            'updated_at',
        ]

        read_only_fields = [
            'id',
            'status',
            'created_at',
            'updated_at',
        ]

    def validate_inspector(self, value):

        if value.role != User.Role.INSPECTOR:
            raise serializers.ValidationError(
                "Only approved Inspectors can conduct inspections."
            )

        if not value.is_active:
            raise serializers.ValidationError(
                "Inspector account is inactive."
            )

        if value.approval_status != User.ApprovalStatus.APPROVED:
            raise serializers.ValidationError(
                "Inspector account is not approved."
            )

        return value


class InspectionUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = Inspection

        fields = [
            'building',
            'inspector',
            'inspection_type',
            'inspection_date',
        ]

    def validate_inspector(self, value):

        if (
            value.role != User.Role.INSPECTOR
            or not value.is_active
            or value.approval_status != User.ApprovalStatus.APPROVED
        ):
            raise serializers.ValidationError(
                "Select an active, approved Inspector."
            )

        return value