
from django.urls import path

from .views import (
    InspectionCreateAPIView,
    InspectionListAPIView,
    InspectionDetailAPIView,
    InspectionUpdateAPIView,
    InspectionStatusUpdateAPIView,
    InspectionCancelAPIView,
    BuildingInspectionHistoryAPIView,
)

urlpatterns = [
    path(
        'create/',
        InspectionCreateAPIView.as_view(),
        name='inspection-create'
    ),
    path(
        'list/',
        InspectionListAPIView.as_view(),
        name='inspection-list'
    ),
    path(
        '<int:pk>/',
        InspectionDetailAPIView.as_view(),
        name='inspection-detail'
    ),
    path(
        '<int:pk>/update/',
        InspectionUpdateAPIView.as_view(),
        name='inspection-update'
    ),
    path(
        '<int:pk>/status/',
        InspectionStatusUpdateAPIView.as_view(),
        name='inspection-status-update'
    ),
    path(
        '<int:pk>/delete/',
        InspectionCancelAPIView.as_view(),
        name='inspection-cancel'
    ),
    path(
        'building/<int:building_id>/history/',
        BuildingInspectionHistoryAPIView.as_view(),
        name='building-inspection-history'
    ),
]
