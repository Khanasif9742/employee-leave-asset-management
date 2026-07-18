from django.shortcuts import render
from django.db.models import Count

from employees.models import Employee
from leaves.models import Leave
from assets.models import AssetRequest


def dashboard(request):

    total_employees = Employee.objects.count()

    active_employees = Employee.objects.filter(
        status="Active"
    ).count()

    inactive_employees = Employee.objects.filter(
        status="Inactive"
    ).count()

    total_leave_requests = Leave.objects.count()

    approved_leaves = Leave.objects.filter(
        status="Approved"
    ).count()

    pending_assets = AssetRequest.objects.filter(
        status="Pending"
    ).count()

    # Department Wise Employees
    department_data = Employee.objects.values(
        "department"
    ).annotate(
        total=Count("department")
    )

    departments = []
    totals = []

    for item in department_data:
        departments.append(item["department"])
        totals.append(item["total"])

    context = {
        "total_employees": total_employees,
        "active_employees": active_employees,
        "inactive_employees": inactive_employees,
        "total_leave_requests": total_leave_requests,
        "approved_leaves": approved_leaves,
        "pending_assets": pending_assets,
        "departments": departments,
        "totals": totals,
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context
    )