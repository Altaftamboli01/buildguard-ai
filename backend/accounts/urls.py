from django.urls import path
from .views import LogoutAPIView, RegisterAPIView
from django.urls import path
from .views import RegisterAPIView, LoginAPIView ,LogoutAPIView
from django.urls import path
from .views import (
    RegisterAPIView,
    LoginAPIView,
    LogoutAPIView,
    UserProfileAPIView,
    InspectorTestAPIView,
)

urlpatterns = [
    path('register/', RegisterAPIView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('Logout/', LogoutAPIView.as_view(), name='logout'),
    path('profile/', UserProfileAPIView.as_view(), name='profile'),
    path('inspector-test/', InspectorTestAPIView.as_view(), name='inspector-test'),
]
