from django.contrib import admin
from .models import Employee, Attendance, Payroll


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "employee_id",
        "user",
        "department",
        "phone",
    )

    search_fields = (
        "employee_id",
        "user__username",
        "department",
    )

    list_filter = (
        "department",
    )

    ordering = (
        "employee_id",
    )


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("employee", "date", "status")
    list_filter = ("status", "date")
    search_fields = ("employee__username",)


@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = (
        "employee",
        "basic_salary",
        "net_salary",
        "salary_month",
    )