from django.contrib import admin
from .models import Equipment, CalibrationRecord, UsageLog, Project, Surveyor

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('equipment_id', 'type', 'model', 'is_active')
    search_fields = ('equipment_id', 'model', 'serial_number')


@admin.register(CalibrationRecord)
class CalibrationRecordAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'calibration_date', 'next_due_date', 'performed_by')
    list_filter = ('calibration_date',)


@admin.register(UsageLog)
class UsageLogAdmin(admin.ModelAdmin):
    list_display = ('equipment', 'surveyor', 'project', 'date_used')
    list_filter = ('date_used',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'start_date', 'end_date')


@admin.register(Surveyor)
class SurveyorAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'department')
