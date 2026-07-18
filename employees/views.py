from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import HttpResponse

import openpyxl

from .models import Employee
from .forms import EmployeeForm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
from .decorators import admin_required

@login_required
def employee_list(request):

    employees = Employee.objects.all()

    # Search
    search = request.GET.get("search")
    if search:
        employees = employees.filter(username__icontains=search)

    # Department Filter
    department = request.GET.get("department")
    if department:
        employees = employees.filter(department__icontains=department)

    # Pagination
    paginator = Paginator(employees, 10)
    page_number = request.GET.get("page")
    employees = paginator.get_page(page_number)

    return render(
        request,
        "employee/list.html",
        {"employees": employees},
    )


@login_required
def employee_add(request):

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect("employee_list")

    else:

        form = EmployeeForm()

    return render(
        request,
        "employee/form.html",
        {"form": form}
    )


@login_required
def employee_edit(request, id):

    employee = get_object_or_404(Employee, id=id)

    if request.method == "POST":

        form = EmployeeForm(
            request.POST,
            request.FILES,
            instance=employee
        )

        if form.is_valid():
            form.save()
            return redirect("employee_list")

    else:

        form = EmployeeForm(instance=employee)

    return render(
        request,
        "employee/form.html",
        {"form": form}
    )


@login_required
def employee_delete(request, id):

    employee = get_object_or_404(Employee, id=id)
    employee.delete()

    return redirect("employee_list")


@login_required
def employee_detail(request, id):

    employee = get_object_or_404(Employee, id=id)

    return render(
        request,
        "employee/detail.html",
        {
            "employee": employee
        }
    )


@login_required
def export_excel(request):

    workbook = openpyxl.Workbook()

    sheet = workbook.active
    sheet.title = "Employees"

    sheet.append([
        "Employee ID",
        "Name",
        "Department",
        "Phone",
        "Status",
    ])

    employees = Employee.objects.all()

    for employee in employees:

        sheet.append([
            employee.employee_id,
            employee.username,
            employee.department,
            employee.phone,
            employee.status,
        ])

    response = HttpResponse(
        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    response["Content-Disposition"] = 'attachment; filename="employees.xlsx"'

    workbook.save(response)

    return response



def export_pdf(request):

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="employees.pdf"'

    pdf = SimpleDocTemplate(response)

    data = [
        ["Employee ID", "Name", "Department", "Phone", "Status"]
    ]

    employees = Employee.objects.all()

    for employee in employees:
        data.append([
            employee.employee_id,
            employee.username,
            employee.department,
            employee.phone,
            employee.status,
        ])

    table = Table(data)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),

        ("GRID", (0, 0), (-1, -1), 1, colors.black),

        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

        ("ALIGN", (0, 0), (-1, -1), "CENTER"),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
    ]))

    pdf.build([table])

    return response


from .models import Attendance
from .forms import AttendanceForm
from django.shortcuts import render, redirect, get_object_or_404


def attendance_list(request):
    attendance = Attendance.objects.all()
    return render(request, "employee/attendance_list.html", {"attendance": attendance})


def attendance_add(request):
    if request.method == "POST":
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("attendance_list")
    else:
        form = AttendanceForm()

    return render(request, "employee/attendance_add.html", {"form": form})


def attendance_edit(request, id):
    attendance = get_object_or_404(Attendance, id=id)

    if request.method == "POST":
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            return redirect("attendance_list")
    else:
        form = AttendanceForm(instance=attendance)

    return render(request, "employee/attendance_edit.html", {"form": form})


def attendance_delete(request, id):
    attendance = get_object_or_404(Attendance, id=id)

    if request.method == "POST":
        attendance.delete()
        return redirect("attendance_list")

    return render(request, "employee/attendance_delete.html", {"attendance": attendance})