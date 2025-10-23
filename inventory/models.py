from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Surveyor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Equipment(models.Model):
    EQUIPMENT_TYPES = [
        ('GPS', 'GPS Unit'),
        ('TS', 'Total Station'),
        ('DL', 'Dumpy Level'),
        ('GD', 'GPS Grader'),
    ]

    equipment_id = models.CharField(max_length=50, unique=True)
    type = models.CharField(max_length=3, choices=EQUIPMENT_TYPES)
    model = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, unique=True)
    purchase_date = models.DateField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.equipment_id} - {self.get_type_display()} ({self.model})"


class CalibrationRecord(models.Model):
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='calibrations')
    calibration_date = models.DateField(default=timezone.now)
    next_due_date = models.DateField()
    performed_by = models.CharField(max_length=100)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"Calibration for {self.equipment.equipment_id} on {self.calibration_date}"


class Project(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name


class UsageLog(models.Model):
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name='usage_logs')
    surveyor = models.ForeignKey(Surveyor, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.SET_NULL, null=True, blank=True)
    date_used = models.DateField(default=timezone.now)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.equipment} used by {self.surveyor} on {self.date_used}"
