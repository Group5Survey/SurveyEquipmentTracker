from django import forms
from .models import Equipment, CalibrationRecord, UsageLog, Project, Surveyor


class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ['equipment_id', 'type', 'model', 'serial_number', 'purchase_date', 'is_active']
        widgets = {
            'purchase_date': forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

class CalibrationRecordForm(forms.ModelForm):
    class Meta:
        model = CalibrationRecord
        fields = ['equipment', 'calibration_date', 'next_due_date', 'performed_by', 'remarks']

class UsageLogForm(forms.ModelForm):
    class Meta:
        model = UsageLog
        fields = ['equipment', 'surveyor', 'project', 'date_used', 'remarks']

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name', 'location', 'start_date', 'end_date']

class SurveyorForm(forms.ModelForm):
    class Meta:
        model = Surveyor
        fields = ['user', 'phone', 'department']


class AssignSurveyorForm(forms.Form):
    surveyor = forms.ModelChoiceField(
        queryset=Surveyor.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'})
    )