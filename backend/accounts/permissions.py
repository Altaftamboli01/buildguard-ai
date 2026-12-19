
from rest_framework.permissions import BasePermission
from .models import User


class IsAdminRole(BasePermission):
    """Allow access only to administrators."""

    def has_permission(self, request, view):
        user = request.user

        return (
            user.is_authenticated
            and user.is_active
            and (
                user.is_superuser
                or user.is_staff
                or (
                    user.role == User.Role.ADMIN
                    and user.approval_status == User.ApprovalStatus.APPROVED
                )
            )
        )


class IsInspector(BasePermission):
    """Allow access only to approved inspectors."""

    def has_permission(self, request, view):
        user = request.user

        return (
            user.is_authenticated
            and user.is_active
            and user.role == User.Role.INSPECTOR
            and user.approval_status == User.ApprovalStatus.APPROVED
        )


class IsContractor(BasePermission):
    """Allow access only to approved contractors."""

    def has_permission(self, request, view):
        user = request.user

        return (
            user.is_authenticated
            and user.is_active
            and user.role == User.Role.CONTRACTOR
            and user.approval_status == User.ApprovalStatus.APPROVED
        )


class IsBuildingOwner(BasePermission):
    """Allow access only to approved building owners."""

    def has_permission(self, request, view):
        user = request.user

        return (
            user.is_authenticated
            and user.is_active
            and user.role == User.Role.BUILDING_OWNER
            and user.approval_status == User.ApprovalStatus.APPROVED
        )



class CanManageBuildingAssignments(BasePermission):
    def has_permission(self, request, view):
        user = request.user

        return (
            user.is_authenticated
            and user.is_active
            and user.approval_status == User.ApprovalStatus.APPROVED
            and (
                user.is_superuser
                or user.is_staff
                or user.role in [
                    User.Role.ADMIN,
                    User.Role.BUILDING_OWNER,
                ]
            )
        )

