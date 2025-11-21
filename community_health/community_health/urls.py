from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from rest_framework.routers import DefaultRouter
from hospitals.views import HospitalViewSet
from emergencies.views import EmergencyReportViewSet
from donors.views import BloodDonorViewSet
from . views import *



router = DefaultRouter()
router.register(r'hospitals', HospitalViewSet, basename='hospital')
router.register(r'reports', EmergencyReportViewSet, basename='report')
router.register(r'donors', BloodDonorViewSet, basename='donor')


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('login', permanent=False)),
    path("donor/", include("donors.urls")), 
    path('emergency/' , include('emergencies.urls')),
    path('hospital/' , include('hospitals.urls')),
    path('users/' , include("accounts.urls")),
    path('api/', include(router.urls)),   # All API endpoints will be under /api/
]