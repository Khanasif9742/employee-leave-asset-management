from django.contrib import admin

# Register your models here.

from .models import AssetRequest


@admin.register(AssetRequest)
class AssetRequestAdmin(admin.ModelAdmin):

    list_display = (
        "employee",
        "asset_type",
        "status",
        "requested_at",
    )

    search_fields = (
        "employee__name",
    )

    list_filter = (
        "status",
        "asset_type",
    )

    ordering = (
        "-requested_at",
    )

    date_hierarchy = "requested_at"

    readonly_fields = (
        "requested_at",
    )

    list_per_page = 10
