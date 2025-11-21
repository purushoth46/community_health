from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .views import BloodDonorViewSet

router = DefaultRouter()
router.register(r'api/donors', BloodDonorViewSet)

urlpatterns = [
    path("dashboard/", views.donor_dashboard, name="donor_dashboard"),
    path("form/", views.donor_form, name="donor_form"),
    path("requests/", views.donor_requests, name="donor_requests"),
    path("search/", views.donor_search, name="donor_search"),
    path("directory/", views.donor_directory, name="donor_directory"),
    path("update/", views.update_availability, name="update_availability"),
    path("requests/accept/<int:report_id>/", views.accept_request, name="accept_request"),
    path("requests/resolve/<int:report_id>/", views.resolve_request, name="resolve_request"),
    path("history/", views.donor_history, name="donor_history"), 
    
    path("", include(router.urls)),  # REST API
]
