from django.contrib import admin
from .models import Leave


@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = (
        'employee',
        'leave_type',
        'start_date',
        'end_date',
        'status',
    )

    search_fields = (
        'employee__employee_id',
    )

    list_filter = (
        'status',
        'leave_type',
    )

    ordering = (
        "-start_date",
    )

    date_hierarchy = "start_date"

    list_per_page = 10