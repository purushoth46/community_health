from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Profile
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required
from donors.models import BloodDonor
from emergencies.models import EmergencyReport

# Donor Dashboard
@login_required
def donor_dashboard(request):
    return render(request, "donor/dashboard.html")


@login_required
def patient_dashboard(request):
    my_reports = EmergencyReport.objects.filter(created_by=request.user).order_by('-created_at')

    return render(request, "accounts/patient_dashboard.html", {
        "my_reports": my_reports
    })

# Hospital Dashboard
@login_required
def hospital_dashboard(request):
    return render(request, "hospital/dashboard.html")


@staff_member_required
def admin_dashboard(request):
    emergencies = EmergencyReport.objects.all().order_by("-created_at")
    donors = BloodDonor.objects.all().order_by("blood_group")

    stats = {
        "total_emergencies": emergencies.count(),
        "pending_emergencies": emergencies.filter(status="Pending").count(),
        "in_progress": emergencies.filter(status="In Progress").count(),
        "resolved": emergencies.filter(status="Resolved").count(),
        "total_donors": donors.count(),
        "available_donors": donors.filter(availability=True).count(),
    }

    return render(request, "admin_panel/dashboard.html", {
        "emergencies": emergencies,
        "donors": donors,
        "stats": stats,
    })


@staff_member_required
def update_emergency_status(request, report_id):
    report = get_object_or_404(EmergencyReport, id=report_id)

    if request.method == "POST":
        new_status = request.POST.get("status")
        if new_status in ["Pending", "In Progress", "Resolved"]:
            report.status = new_status
            report.save()
            messages.success(request, f"Emergency status updated to {new_status}")
        else:
            messages.error(request, "Invalid status value.")
        return redirect("admin_dashboard")

    return render(request, "admin_panel/update_status.html", {"report": report})


def toggle_donor_availability(request, donor_id):
    donor = get_object_or_404(BloodDonor, id=donor_id)
    donor.availability = not donor.availability
    donor.save()
    return redirect("admin_dashboard")

def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        selected_role = request.POST.get("role")  # role from login form

        # Step 1: Validate username & password
        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, "Invalid username or password.")
            return render(request, "accounts/login.html")

        # Step 2: Validate role
        actual_role = user.profile.role  # from Profile model
        if selected_role != actual_role:
            messages.error(request, f"Role mismatch! Your account role is '{actual_role}'.")
            return render(request, "accounts/login.html")

        # Step 3: Login user
        login(request, user)
        messages.success(request, f"Welcome {username}! You logged in as {actual_role}.")

        # Step 4: Redirect based on role
        if actual_role == "admin":
            return redirect("admin_dashboard")
        elif actual_role == "donor":
            return redirect("donor_dashboard")
        elif actual_role == "patient":
            return redirect("patient_dashboard")
        elif actual_role == "hospital":
            return redirect("hospital_dashboard")

    return render(request, "accounts/login.html")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        role = request.POST.get("role")

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect("register")

        user = User.objects.create_user(username=username, email=email, password=password)

        # ✅ profile already created by signal → just update
        user.profile.role = role
        user.profile.save()

        messages.success(request, "Account created successfully! Please log in.")
        return redirect("login")

    return render(request, "accounts/register.html")




def user_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully")
    return redirect("login")