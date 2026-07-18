from django.db import models
from employees.models import Employee
from datetime import datetime


class Attendance(models.Model):

    STATUS_CHOICES = [
        ("Present", "Present"),
        ("Absent", "Absent"),
        ("Late", "Late"),
        ("Half Day", "Half Day"),
        ("Leave", "Leave"),
    ]

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    check_in = models.TimeField()

    check_out = models.TimeField(
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Present"
    )

    working_hours = models.CharField(
        max_length=20,
        blank=True
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def save(self, *args, **kwargs):

        # Calculate working hours
        if self.check_in and self.check_out:

            in_time = datetime.combine(datetime.today(), self.check_in)
            out_time = datetime.combine(datetime.today(), self.check_out)

            diff = out_time - in_time

            total_seconds = int(diff.total_seconds())

            if total_seconds < 0:
                total_seconds = 0

            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60

            self.working_hours = f"{hours}h {minutes}m"

            # Auto Status
            if total_seconds >= 8 * 3600:
                if self.check_in.hour > 9 or (
                    self.check_in.hour == 9 and self.check_in.minute > 15
                ):
                    self.status = "Late"
                else:
                    self.status = "Present"

            elif total_seconds >= 4 * 3600:
                self.status = "Half Day"

            else:
                self.status = "Absent"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.employee.username} - {self.date}"