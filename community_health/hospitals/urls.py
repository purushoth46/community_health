from django.urls import path
from . import views

urlpatterns = [
    path("dashboard/", views.hospital_dashboard, name="hospital_dashboard"),
    path("register/", views.hospital_register, name="hospital_register"),
    path("delete/", views.hospital_delete, name="hospital_delete"),
]
