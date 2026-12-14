
from django.urls import path
from .views import BuildingCreateAPIView

urlpatterns = [
    path(
        'create/',
        BuildingCreateAPIView.as_view(),
        name='building-create'
    ),
]
