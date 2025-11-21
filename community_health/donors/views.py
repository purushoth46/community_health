from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import BloodDonor
from .serializers import BloodDonorSerializer
from emergencies.models import EmergencyReport
from django.shortcuts import get_object_or_404
from django.contrib import messages

# ---------- Template Views ----------


@login_required
def accept_request(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)
    if report.status == "Pending":  # only accept if still pending
        report.status = "In Progress"
        report.accepted_by = request.user
        report.save()
    return redirect("donor_requests")

@login_required
def resolve_request(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)
    if report.status == "In Progress":  # only resolve if in progress
        report.status = "Resolved"
        report.save()
    return redirect("donor_requests")

@login_required

def donor_requests(request):
    # get logged-in donor
    donor = get_object_or_404(BloodDonor, user=request.user)

    # find emergencies that match donor blood group + location
    matching_requests = EmergencyReport.objects.filter(
        blood_group=donor.blood_group,
        location__iexact=donor.location,  # case insensitive match
        status__in=["Pending", "In Progress"]
    )

    return render(request, "donor/matching_requests.html", {"requests": matching_requests})


@login_required
def donor_dashboard(request):
    return render(request, "donor/dashboard.html")


@login_required
def donor_form(request):
    if request.method == "POST":
        name = request.POST.get("name")
        blood_group = request.POST.get("blood_group")
        location = request.POST.get("location")
        contact = request.POST.get("contact")
        availability = request.POST.get("availability") == "true"

        # ✅ avoid duplicate donor for same user
        donor, created = BloodDonor.objects.get_or_create(
            user=request.user,
            defaults={
                "name": name,
                "blood_group": blood_group,
                "location": location,
                "contact": contact,
                "availability": availability,
            }
        )

        if not created:
            # If donor already exists, update details instead
            donor.name = name
            donor.blood_group = blood_group
            donor.location = location
            donor.contact = contact
            donor.availability = availability
            donor.save()

        return redirect("donor_dashboard")

    return render(request, "donor/donor_form.html")


@login_required
def donor_search(request):
    return render(request, "donor/donor_search.html")


@login_required
def donor_directory(request):
    donors = BloodDonor.objects.filter(availability=True)  # only available donors
    return render(request, "donor/donor_directory.html", {"donors": donors})

@login_required
def update_availability(request):
    donor = getattr(request.user, "donor_profile", None)
    if not donor:
        return redirect("donor_form")  # if not registered, redirect

    if request.method == "POST":
        availability = request.POST.get("availability") == "true"
        donor.availability = availability
        donor.save()
        return redirect("donor_dashboard")

    return render(request, "donor/update_availability.html", {"donor": donor})


@login_required
def donor_history(request):
    reports = EmergencyReport.objects.filter(accepted_by=request.user).order_by("-created_at")
    return render(request, "donor/donor_history.html", {"reports": reports})


# ---------- API (Django REST Framework) ----------

class BloodDonorViewSet(viewsets.ModelViewSet):
    queryset = BloodDonor.objects.all()
    serializer_class = BloodDonorSerializer

    # Enable filtering
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['blood_group', 'location', 'availability']
    search_fields = ['name', 'contact']
