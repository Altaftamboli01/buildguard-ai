from django.contrib import admin
from django.urls import path, include
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/buildings/', include('buildings.urls')),
    path('api/inspections/', include('inspections.urls')),
]
