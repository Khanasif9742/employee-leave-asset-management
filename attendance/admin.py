from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    list_display = (
        "employee",
        "date",
        "check_in",
        "check_out",
        "working_hours",
        "status",
        "created_at",
    )

    search_fields = (
        "employee__username",
        "employee__employee_id",
        "status",
    )

    list_filter = (
        "status",
        "date",
    )

    ordering = (
        "-date",
        "-id",
    )

    list_per_page = 10

    readonly_fields = (
        "working_hours",
        "created_at",
    )

    date_hierarchy = "date"