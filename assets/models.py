from django.db import models
from employees.models import Employee


class AssetRequest(models.Model):

    ASSET_TYPES = [
        ("Laptop", "Laptop"),
        ("Monitor", "Monitor"),
        ("Keyboard", "Keyboard"),
        ("Headset", "Headset"),
    ]

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
    ]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)

    asset_type = models.CharField(
        max_length=20,
        choices=ASSET_TYPES
    )

    reason = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.name} - {self.asset_type}"