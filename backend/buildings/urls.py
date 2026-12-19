from accounts.models import User
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework import status
from django.urls import path
from .views import (
    BuildingCreateAPIView,
    BuildingAssignmentAPIView,
    BuildingListAPIView,
    BuildingDetailAPIView,
    BuildingUpdateAPIView,
    BuildingDeleteAPIView,
)

urlpatterns = [
    path('create/', BuildingCreateAPIView.as_view(), name='building-create'),
    path('assign/', BuildingAssignmentAPIView.as_view(), name='building-assign'),
    path('list/', BuildingListAPIView.as_view(), name='building-list'),
    path('detail/<int:pk>/', BuildingDetailAPIView.as_view(), name='building-detail'),
    path('update/<int:pk>/', BuildingUpdateAPIView.as_view(), name='building-update'),
    path('delete/<int:pk>/', BuildingDeleteAPIView.as_view(), name='building-delete'),
]

class BuildingDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        user = request.user

        if (
            not user.is_active
            or user.approval_status != 'APPROVED'
        ):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Admin access
        if user.is_superuser or user.is_staff or user.role == 'ADMIN':
            buildings = Building.objects.all()

        # Building Owner access
        elif user.role == 'BUILDING_OWNER':
            buildings = Building.objects.filter(owner=user)

        # Inspector and Contractor access
        elif user.role in ['INSPECTOR', 'CONTRACTOR']:
            buildings = Building.objects.filter(
                memberships__user=user,
                memberships__role=user.role,
                memberships__status='ACTIVE'
            )

        else:
            buildings = Building.objects.none()

        building = get_object_or_404(buildings, pk=pk)

        serializer = BuildingSerializer(building)

        return Response({
            "message": "Building details retrieved successfully!",
            "building": serializer.data
        })


path(
    'detail/<int:pk>/',
    BuildingDetailAPIView.as_view(),
    name='building-detail'
),


class BuildingDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        user = request.user

        if (
            not user.is_active
            or user.approval_status != User.ApprovalStatus.APPROVED
        ):
            return Response(
                {"error": "Account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        if user.is_superuser or user.is_staff or user.role == User.Role.ADMIN:
            building = get_object_or_404(Building, pk=pk)

        elif user.role == User.Role.BUILDING_OWNER:
            building = get_object_or_404(
                Building, pk=pk, owner=user
            )

        elif user.role in [User.Role.INSPECTOR, User.Role.CONTRACTOR]:
            membership = get_object_or_404(
                BuildingMembership,
                building_id=pk,
                user=user,
                role=user.role,
                status=BuildingMembership.Status.ACTIVE
            )
            building = membership.building

        else:
            return Response(
                {"error": "Access denied."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = BuildingSerializer(building)
        return Response(serializer.data, status=status.HTTP_200_OK)
