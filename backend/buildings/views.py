
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .serializers import BuildingSerializer
from accounts.permissions import IsBuildingOwner
from rest_framework.permissions import IsAuthenticated

from django.db import IntegrityError
from accounts.permissions import CanManageBuildingAssignments, IsBuildingOwner
from .models import Building, BuildingMembership
from .serializers import BuildingSerializer, BuildingMembershipSerializer


class BuildingCreateAPIView(APIView):

    permission_classes = [IsBuildingOwner]

    def post(self, request):

        serializer = BuildingSerializer(data=request.data)

        if serializer.is_valid():
            building = serializer.save(owner=request.user)

            return Response(
                {
                    "message": "Building registered successfully!",
                    "building": BuildingSerializer(building).data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )



class BuildingAssignmentAPIView(APIView):
    permission_classes = [CanManageBuildingAssignments]

    def post(self, request):
        serializer = BuildingMembershipSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        building = serializer.validated_data['building']

        # Building Owners can assign users only to their own buildings.
        if (
            request.user.role == 'BUILDING_OWNER'
            and not request.user.is_superuser
            and not request.user.is_staff
            and building.owner_id != request.user.id
        ):
            return Response(
                {"error": "You can assign members only to your own buildings."},
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            membership = serializer.save()
        except IntegrityError:
            return Response(
                {"error": "This user is already assigned to this building."},
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            {
                "message": "Building member assigned successfully!",
                "membership": BuildingMembershipSerializer(membership).data
            },
            status=status.HTTP_201_CREATED
        )



class BuildingListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        if (
            not user.is_active
            or user.approval_status != 'APPROVED'
        ):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        # Admin can view all buildings
        if (
            user.is_superuser
            or user.is_staff
            or user.role == 'ADMIN'
        ):
            buildings = Building.objects.all()

        # Building Owner can view their own buildings
        elif user.role == 'BUILDING_OWNER':
            buildings = Building.objects.filter(owner=user)

        # Inspector and Contractor can view assigned buildings
        elif user.role in ['INSPECTOR', 'CONTRACTOR']:
            buildings = Building.objects.filter(
                memberships__user=user,
                memberships__status='ACTIVE',
                memberships__role=user.role
            )

        else:
            buildings = Building.objects.none()

        serializer = BuildingSerializer(buildings, many=True)

        return Response({
            "count": buildings.count(),
            "buildings": serializer.data
        })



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

        if user.is_superuser or user.is_staff or user.role == 'ADMIN':
            buildings = Building.objects.all()

        elif user.role == 'BUILDING_OWNER':
            buildings = Building.objects.filter(owner=user)

        elif user.role in ['INSPECTOR', 'CONTRACTOR']:
            buildings = Building.objects.filter(
                memberships__user=user,
                memberships__status='ACTIVE',
                memberships__role=user.role
            )

        else:
            return Response(
                {"error": "Access denied."},
                status=status.HTTP_403_FORBIDDEN
            )

        building = get_object_or_404(buildings, pk=pk)

        serializer = BuildingSerializer(building)

        return Response(serializer.data, status=status.HTTP_200_OK)

class BuildingUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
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

        else:
            return Response(
                {"error": "You do not have permission to update buildings."},
                status=status.HTTP_403_FORBIDDEN
            )

        building = get_object_or_404(buildings, pk=pk)

        serializer = BuildingSerializer(
            building,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Building updated successfully!",
                "building": serializer.data
            })

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class BuildingDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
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

        else:
            return Response(
                {"error": "You cannot delete buildings."},
                status=status.HTTP_403_FORBIDDEN
            )

        building = get_object_or_404(buildings, pk=pk)

        building.delete()

        return Response(
            {"message": "Building deleted successfully!"},
            status=status.HTTP_200_OK
        )