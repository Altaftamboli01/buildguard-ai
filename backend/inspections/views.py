from django.db.models import Q
from django.utils.dateparse import parse_date
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination

from accounts.models import User
from buildings.models import Building, BuildingMembership

from .models import Inspection
from .serializers import (
    InspectionSerializer,
    InspectionUpdateSerializer
)


# -----------------------------------
# Common permission helpers
# -----------------------------------

def approved_user(user):

    return (
        user.is_authenticated
        and user.is_active
        and user.approval_status == User.ApprovalStatus.APPROVED
    )


def is_admin(user):

    return (
        user.is_superuser
        or user.is_staff
        or user.role == User.Role.ADMIN
    )


def can_access_building(user, building):

    if is_admin(user):
        return True

    if user.role == User.Role.BUILDING_OWNER:
        return building.owner_id == user.id

    if user.role in [
        User.Role.INSPECTOR,
        User.Role.CONTRACTOR
    ]:
        return BuildingMembership.objects.filter(
            building=building,
            user=user,
            status=BuildingMembership.Status.ACTIVE
        ).exists()

    return False


def can_access_inspection(user, inspection):

    return can_access_building(user, inspection.building)


# -----------------------------------
# Pagination
# -----------------------------------

class InspectionPagination(PageNumberPagination):

    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 50


# -----------------------------------
# Create Inspection
# -----------------------------------

class InspectionCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        if not (
            is_admin(user)
            or user.role == User.Role.BUILDING_OWNER
        ):
            return Response(
                {"error": "You cannot schedule inspections."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = InspectionSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        building = serializer.validated_data['building']
        inspector = serializer.validated_data['inspector']

        if not can_access_building(user, building):
            return Response(
                {"error": "You cannot schedule inspections for this building."},
                status=status.HTTP_403_FORBIDDEN
            )

        assigned = BuildingMembership.objects.filter(
            building=building,
            user=inspector,
            role=User.Role.INSPECTOR,
            status=BuildingMembership.Status.ACTIVE
        ).exists()

        if not assigned:
            return Response(
                {"error": "Inspector is not assigned to this building."},
                status=status.HTTP_400_BAD_REQUEST
            )

        inspection = serializer.save(
            status=Inspection.Status.SCHEDULED
        )

        return Response(
            {
                "message": "Inspection scheduled successfully.",
                "inspection": InspectionSerializer(inspection).data
            },
            status=status.HTTP_201_CREATED
        )


# -----------------------------------
# List and Filter Inspections
# -----------------------------------

class InspectionListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        if is_admin(user):

            inspections = Inspection.objects.all()

        elif user.role == User.Role.BUILDING_OWNER:

            inspections = Inspection.objects.filter(
                building__owner=user
            )

        elif user.role in [
            User.Role.INSPECTOR,
            User.Role.CONTRACTOR
        ]:

            inspections = Inspection.objects.filter(
                building__memberships__user=user,
                building__memberships__status=BuildingMembership.Status.ACTIVE
            )

            if user.role == User.Role.INSPECTOR:
                inspections = inspections.filter(inspector=user)

        else:
            return Response(
                {"error": "Permission denied."},
                status=status.HTTP_403_FORBIDDEN
            )

        inspections = inspections.select_related(
            'building',
            'inspector'
        ).distinct()

        # Filter by status
        inspection_status = request.query_params.get('status')

        if inspection_status:

            valid_statuses = Inspection.Status.values

            if inspection_status not in valid_statuses:
                return Response(
                    {"error": "Invalid inspection status."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            inspections = inspections.filter(
                status=inspection_status
            )

        # Filter by inspection type
        inspection_type = request.query_params.get('type')

        if inspection_type:

            valid_types = Inspection.InspectionType.values

            if inspection_type not in valid_types:
                return Response(
                    {"error": "Invalid inspection type."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            inspections = inspections.filter(
                inspection_type=inspection_type
            )

        # Filter by building
        building_id = request.query_params.get('building')

        if building_id:

            if not building_id.isdigit():
                return Response(
                    {"error": "Invalid building ID."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            inspections = inspections.filter(
                building_id=int(building_id)
            )

        # Filter by Inspector
        inspector_id = request.query_params.get('inspector')

        if inspector_id:

            if not inspector_id.isdigit():
                return Response(
                    {"error": "Invalid Inspector ID."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            inspections = inspections.filter(
                inspector_id=int(inspector_id)
            )

        # Filter by date range
        date_from = request.query_params.get('date_from')
        date_to = request.query_params.get('date_to')

        if date_from:

            parsed_from = parse_date(date_from)

            if not parsed_from:
                return Response(
                    {"error": "Invalid date_from format. Use YYYY-MM-DD."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            inspections = inspections.filter(
                inspection_date__gte=parsed_from
            )

        if date_to:

            parsed_to = parse_date(date_to)

            if not parsed_to:
                return Response(
                    {"error": "Invalid date_to format. Use YYYY-MM-DD."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            inspections = inspections.filter(
                inspection_date__lte=parsed_to
            )

        if date_from and date_to and parsed_from > parsed_to:
            return Response(
                {"error": "date_from cannot be later than date_to."},
                status=status.HTTP_400_BAD_REQUEST
            )

        inspections = inspections.order_by(
            '-inspection_date',
            '-created_at'
        )

        paginator = InspectionPagination()

        page = paginator.paginate_queryset(
            inspections,
            request
        )

        serializer = InspectionSerializer(page, many=True)

        return paginator.get_paginated_response(
            serializer.data
        )


# -----------------------------------
# Inspection Detail
# -----------------------------------

class InspectionDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, pk):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        inspection = get_object_or_404(
            Inspection.objects.select_related(
                'building',
                'inspector'
            ),
            pk=pk
        )

        if not can_access_inspection(user, inspection):
            return Response(
                {"error": "You cannot access this inspection."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = InspectionSerializer(inspection)

        return Response(serializer.data)


# -----------------------------------
# Update Inspection Details
# -----------------------------------

class InspectionUpdateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, pk):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        inspection = get_object_or_404(
            Inspection,
            pk=pk
        )

        if not (
            is_admin(user)
            or (
                user.role == User.Role.BUILDING_OWNER
                and inspection.building.owner_id == user.id
            )
        ):
            return Response(
                {"error": "Only the Admin or owning Building Owner can update scheduling details."},
                status=status.HTTP_403_FORBIDDEN
            )

        if inspection.status in [
            Inspection.Status.COMPLETED,
            Inspection.Status.CANCELLED
        ]:
            return Response(
                {"error": "Completed or cancelled inspections cannot be edited."},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = InspectionUpdateSerializer(
            inspection,
            data=request.data,
            partial=True
        )

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        new_building = serializer.validated_data.get(
            'building',
            inspection.building
        )

        new_inspector = serializer.validated_data.get(
            'inspector',
            inspection.inspector
        )

        if not can_access_building(user, new_building):
            return Response(
                {"error": "You cannot manage the selected building."},
                status=status.HTTP_403_FORBIDDEN
            )

        assigned = BuildingMembership.objects.filter(
            building=new_building,
            user=new_inspector,
            role=User.Role.INSPECTOR,
            status=BuildingMembership.Status.ACTIVE
        ).exists()

        if not assigned:
            return Response(
                {"error": "Inspector is not assigned to the selected building."},
                status=status.HTTP_400_BAD_REQUEST
            )

        inspection = serializer.save()

        return Response({
            "message": "Inspection details updated successfully.",
            "inspection": InspectionSerializer(inspection).data
        })


# -----------------------------------
# Update Status
# -----------------------------------

class InspectionStatusUpdateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    ALLOWED_TRANSITIONS = {
        Inspection.Status.SCHEDULED: [
            Inspection.Status.IN_PROGRESS
        ],
        Inspection.Status.IN_PROGRESS: [
            Inspection.Status.COMPLETED
        ],
    }

    def patch(self, request, pk):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        inspection = get_object_or_404(
            Inspection,
            pk=pk
        )

        if not (
            user.role == User.Role.INSPECTOR
            and inspection.inspector_id == user.id
        ):
            return Response(
                {"error": "Only the assigned Inspector can update inspection status."},
                status=status.HTTP_403_FORBIDDEN
            )

        if inspection.status in [
            Inspection.Status.COMPLETED,
            Inspection.Status.CANCELLED
        ]:
            return Response(
                {"error": "This inspection is already closed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        new_status = request.data.get('status')

        allowed = self.ALLOWED_TRANSITIONS.get(
            inspection.status,
            []
        )

        if new_status not in allowed:
            return Response(
                {
                    "error": "Invalid status transition.",
                    "allowed_next_statuses": allowed
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        inspection.status = new_status

        if 'observations' in request.data:
            inspection.observations = request.data['observations']

        inspection.save()

        return Response({
            "message": "Inspection updated successfully.",
            "inspection": InspectionSerializer(inspection).data
        })


# -----------------------------------
# Cancel Inspection
# -----------------------------------

class InspectionCancelAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        inspection = get_object_or_404(
            Inspection,
            pk=pk
        )

        if not (
            is_admin(user)
            or (
                user.role == User.Role.BUILDING_OWNER
                and inspection.building.owner_id == user.id
            )
        ):
            return Response(
                {"error": "Only Admin or the owning Building Owner can cancel this inspection."},
                status=status.HTTP_403_FORBIDDEN
            )

        if inspection.status == Inspection.Status.COMPLETED:
            return Response(
                {"error": "Completed inspections cannot be cancelled."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if inspection.status == Inspection.Status.CANCELLED:
            return Response(
                {"error": "Inspection is already cancelled."},
                status=status.HTTP_400_BAD_REQUEST
            )

        inspection.status = Inspection.Status.CANCELLED
        inspection.save(update_fields=['status', 'updated_at'])

        return Response({
            "message": "Inspection cancelled. History has been preserved.",
            "inspection": InspectionSerializer(inspection).data
        })


# -----------------------------------
# Building Inspection History
# -----------------------------------

class BuildingInspectionHistoryAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, building_id):

        user = request.user

        if not approved_user(user):
            return Response(
                {"error": "Your account is not approved."},
                status=status.HTTP_403_FORBIDDEN
            )

        building = get_object_or_404(
            Building,
            pk=building_id
        )

        if not can_access_building(user, building):
            return Response(
                {"error": "You cannot access this building's history."},
                status=status.HTTP_403_FORBIDDEN
            )

        inspections = Inspection.objects.filter(
            building=building
        ).select_related(
            'building',
            'inspector'
        ).order_by(
            '-inspection_date',
            '-created_at'
        )

        paginator = InspectionPagination()

        page = paginator.paginate_queryset(
            inspections,
            request
        )

        serializer = InspectionSerializer(page, many=True)

        return paginator.get_paginated_response({
            "building_id": building.id,
            "building_name": building.name,
            "inspection_history": serializer.data
        })