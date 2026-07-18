from django.db import models
from django.contrib.auth.models import User


class Employee(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    STATUS_CHOICES = [
        ("Active", "Active"),
        ("Inactive", "Inactive"),
    ]

    ROLE_CHOICES = [
        ("Admin", "Admin"),
        ("Employee", "Employee"),
    ]

    employee_id = models.CharField(max_length=20, unique=True)
    username = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    joining_date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default="Active"
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default="Employee"
    )

    photo = models.ImageField(
        upload_to="employees/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.username


class Attendance(models.Model):

    STATUS_CHOICES = [
        ("Present", "Present"),
        ("Absent", "Absent"),
        ("Leave", "Leave"),
    ]

    employee = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES
    )

    def __str__(self):
        return f"{self.employee.username} - {self.date}"


class Payroll(models.Model):

    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE
    )

    basic_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    hra = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    bonus = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    deduction = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    net_salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        editable=False,
        default=0
    )

    salary_month = models.DateField()

    def save(self, *args, **kwargs):
        self.net_salary = (
            self.basic_salary
            + self.hra
            + self.bonus
            - self.deduction
        )
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.employee.username} - {self.salary_month}"