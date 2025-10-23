from django.views.generic import ListView, DetailView, CreateView, UpdateView   
from django.urls import reverse_lazy
from .models import Equipment, UsageLog, CalibrationRecord, Project, Surveyor
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import EquipmentForm, CalibrationRecordForm, UsageLogForm, ProjectForm, SurveyorForm
from django.shortcuts import render, get_object_or_404, redirect

class EquipmentListView( ListView):
    model = Equipment
    template_name = 'inventory/equipment_list.html'
    context_object_name = 'equipments'


class EquipmentDetailView(DetailView):
    model = Equipment
    template_name = 'inventory/equipment_detail.html'
    context_object_name = 'equipment'


class UsageLogListView( ListView):
    model = UsageLog
    template_name = 'inventory/usage_log_list.html'
    context_object_name = 'logs'


class UsageLogCreateView( CreateView):
    model = UsageLog
    form_class = UsageLogForm
    template_name = 'inventory/usage_log_form.html'
    success_url = reverse_lazy('usage_log_list')


class CalibrationListView(ListView):
    model = CalibrationRecord
    template_name = 'inventory/calibration_list.html'
    context_object_name = 'calibrations'


class EquipmentCreateView(CreateView):
    model = Equipment
    form_class = EquipmentForm  
    template_name = 'inventory/equipment_form.html'
    success_url = reverse_lazy('equipment_list')


class EquipmentUpdateView(UpdateView):
    model = Equipment
    form_class = EquipmentForm
    template_name = 'inventory/equipment_form.html'
    success_url = reverse_lazy('equipment_list')

class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'inventory/project_form.html'
    success_url = reverse_lazy('project_list')

class SurveyorCreateView(CreateView):
    model = Surveyor
    form_class = SurveyorForm
    template_name = 'inventory/surveyor_form.html'
    success_url = reverse_lazy('surveyor_list')

def assign_equipment_to_surveyor(request, equipment_id, surveyor_id=None):
    equipment = get_object_or_404(Equipment, id=equipment_id)

    if request.method == 'POST':
        form = AssignSurveyorForm(request.POST)
        if form.is_valid():
            surveyor = form.cleaned_data['surveyor']
            equipment.surveyor = surveyor
            equipment.save()
            return redirect('equipment_list')
    else:
        form = AssignSurveyorForm()

    return render(request, 'inventory/assign_equipment.html', {'form': form, 'equipment': equipment})



def admin_dashboard(request):
    return render(request, 'inventory/admin.html')


class ProjectListView(ListView):
    model = Project
    template_name = 'inventory/project_list.html'
    context_object_name = 'projects'

class SurveyorListView(ListView):
    model = Surveyor
    template_name = 'inventory/surveyor_list.html'
    context_object_name = 'surveyors'