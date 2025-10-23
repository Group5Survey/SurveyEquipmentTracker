from django.urls import path
from . import views

urlpatterns = [
    path('', views.EquipmentListView.as_view(), name='equipment_list'),
    path('equipment/<int:pk>/', views.EquipmentDetailView.as_view(), name='equipment_detail'),
    path('usage/', views.UsageLogListView.as_view(), name='usage_log_list'),
    path('usage/add/', views.UsageLogCreateView.as_view(), name='usage_log_add'),
    path('calibrations/', views.CalibrationListView.as_view(), name='calibration_list'),
    path('equipment/add/', views.EquipmentCreateView.as_view(), name='equipment_add'),
    path('equipment/<int:pk>/update/', views.EquipmentUpdateView.as_view(), name='equipment_update'),
    path('equipment/<int:pk>/assign_surveyor/', views.assign_equipment_to_surveyor, name='assign_equipment_to_surveyor'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('projects/', views.ProjectListView.as_view(), name='project_list'),
    path('projects/add/', views.ProjectCreateView.as_view(), name='project_create'),
    path('surveyors/', views.SurveyorListView.as_view(), name='surveyor_list'),
    path('surveyors/add/', views.SurveyorCreateView.as_view(), name='surveyor_create'),
   
]
    
