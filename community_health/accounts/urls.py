from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", views.user_logout, name="logout"),
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("update-status/<int:report_id>/", views.update_emergency_status, name="update_emergency_status"),
    path("hospital-dashboard/", views.hospital_dashboard, name="hospital_dashboard"),
    path("donor-dashboard/", views.donor_dashboard, name="donor_dashboard"),
    path("toggle-donor/<int:donor_id>/", views.toggle_donor_availability, name="toggle_donor_availability"),
    path("patient-dashboard/", views.patient_dashboard, name="patient_dashboard"),
]
