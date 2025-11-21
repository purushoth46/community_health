from rest_framework import viewsets
from .serializers import HospitalSerializer
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from emergencies.models import EmergencyReport
from .models import Hospital
from .forms import HospitalForm
from donors.models import BloodDonor


@login_required
def hospital_dashboard(request):
    try:
        hospital = Hospital.objects.get(user=request.user)
    except Hospital.DoesNotExist:
        hospital = None

    emergencies = EmergencyReport.objects.all()[:5] 
    donors = BloodDonor.objects.filter(availability=True)[:5]  

    return render(request, "hospital_dashboard.html", {
        "hospital": hospital,
        "emergencies": emergencies,
        "donors": donors,
    })

@login_required
def hospital_register(request):
    try:
        hospital = request.user.hospital
    except Hospital.DoesNotExist:
        hospital = None

    if request.method == "POST":
        form = HospitalForm(request.POST, instance=hospital)
        if form.is_valid():
            hospital = form.save(commit=False)
            hospital.user = request.user
            hospital.save()
            return redirect("hospital_dashboard")
    else:
        form = HospitalForm(instance=hospital)

    return render(request, "hospital/register.html", {"form": form})

@login_required
def hospital_delete(request):
    hospital = get_object_or_404(Hospital, user=request.user)
    hospital.delete()
    return redirect("hospital_dashboard")




@login_required
def hospital_delete(request):
    hospital = Hospital.objects.filter(user=request.user).first()
    if hospital:
        hospital.delete()
    return redirect("hospital_register")

@login_required
def accept_emergency(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)
    if report.status == "Pending":
        report.status = "In Progress"
        report.hospital = Hospital.objects.get(user=request.user)
        report.save()
    return redirect("hospital_dashboard")

@login_required
def resolve_emergency(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)
    if report.status == "In Progress":
        report.status = "Resolved"
        report.save()
    return redirect("hospital_dashboard")


class HospitalViewSet(viewsets.ModelViewSet):
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer
