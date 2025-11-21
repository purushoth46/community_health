from django.urls import path
from . import views

urlpatterns = [
    path("report/", views.emergency_report_form, name="emergency_report"),
    path("history/", views.emergency_history, name="emergency_history"),
    path("dashboard/", views.patient_dashboard, name="patient_dashboard"),
    path("accept/<int:report_id>/", views.accept_request, name="accept_request"),
    path("resolve/<int:report_id>/", views.resolve_request, name="resolve_request"),
]
