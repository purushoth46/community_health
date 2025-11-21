from rest_framework import viewsets, permissions
from .serializers import EmergencyReportSerializer
from django.contrib.auth.decorators import login_required
from django.shortcuts import render , redirect, get_object_or_404
from .models import EmergencyReport

@login_required
def emergency_history(request):
    # Show reports created by the logged-in user
    reports = EmergencyReport.objects.filter(patient_name=request.user.username).order_by("-created_at")
    return render(request, "patient/emergency_history.html", {"reports": reports})


@login_required
def emergency_report_form(request):
    if request.method == "POST":
        EmergencyReport.objects.create(
            patient_name=request.POST.get("patient_name"),
            blood_group=request.POST.get("blood_group"),
            description=request.POST.get("description"),
            location=request.POST.get("location"),
            status="Pending",
            created_by=request.user
        )
        return redirect("emergency_history")  # redirect after saving

    return render(request, "patient/emergency_report.html")


def accept_request(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)
    if request.method == "POST" and report.status == "Pending":
        report.status = "In Progress"
        report.accepted_by = request.user  # save donor
        report.save()
    return redirect("donor_requests")

def resolve_request(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)
    if request.method == "POST" and report.status == "In Progress":
        report.status = "Resolved"
        report.save()
    return redirect("donor_requests")



def patient_dashboard(request):
    return render(request, "patient/dashboard.html")



def emergency_history(request):
    return render(request, "patient/emergency_history.html")



class EmergencyReportViewSet(viewsets.ModelViewSet):
    queryset = EmergencyReport.objects.all().order_by("-created_at")
    serializer_class = EmergencyReportSerializer

