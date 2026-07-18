from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib import messages

from .models import Attendance
from .forms import AttendanceForm
from accounts.decorators import admin_required


# ==========================================
# Attendance List
# ==========================================
@login_required
def attendance_list(request):

    attendances = Attendance.objects.select_related(
        "employee"
    ).order_by("-date", "-id")

    # Employee can view only own attendance
    if not request.user.is_superuser:
        attendances = attendances.filter(
            employee__username=request.user.username
        )

    # Search Employee
    search = request.GET.get("search")

    if search:
        attendances = attendances.filter(
            employee__username__icontains=search
        )

    # Filter Date
    date = request.GET.get("date")

    if date:
        attendances = attendances.filter(date=date)

    paginator = Paginator(attendances, 10)
    page = request.GET.get("page")
    attendances = paginator.get_page(page)

    return render(
        request,
        "attendance/list.html",
        {
            "attendances": attendances,
        }
    )


# ==========================================
# Add Attendance
# ==========================================
@login_required
@admin_required
def attendance_add(request):

    if request.method == "POST":

        form = AttendanceForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Attendance added successfully.")
            return redirect("attendance_list")

    else:
        form = AttendanceForm()

    return render(
        request,
        "attendance/form.html",
        {
            "form": form,
            "title": "Add Attendance",
        }
    )


# ==========================================
# Edit Attendance
# ==========================================
@login_required
@admin_required
def attendance_edit(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    if request.method == "POST":

        form = AttendanceForm(
            request.POST,
            instance=attendance
        )

        if form.is_valid():
            form.save()
            messages.success(request, "Attendance updated successfully.")
            return redirect("attendance_list")

    else:

        form = AttendanceForm(
            instance=attendance
        )

    return render(
        request,
        "attendance/form.html",
        {
            "form": form,
            "title": "Edit Attendance",
        }
    )


# ==========================================
# Delete Attendance
# ==========================================
@login_required
@admin_required
def attendance_delete(request, id):

    attendance = get_object_or_404(
        Attendance,
        id=id
    )

    attendance.delete()

    messages.success(request, "Attendance deleted successfully.")

    return redirect("attendance_list")
from django.http import HttpResponse

@login_required
def attendance_list(request):
    return HttpResponse("Attendance View Working")