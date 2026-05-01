from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Patients
    path('patients/',               views.patient_list,   name='patient_list'),
    path('patients/new/',           views.patient_create, name='patient_create'),
    path('patients/<str:pk>/edit/', views.patient_edit,   name='patient_edit'),
    path('patients/<str:pk>/delete/', views.patient_delete, name='patient_delete'),

    # Doctors
    path('doctors/',               views.doctor_list,   name='doctor_list'),
    path('doctors/new/',           views.doctor_create, name='doctor_create'),
    path('doctors/<str:pk>/edit/', views.doctor_edit,   name='doctor_edit'),
    path('doctors/<str:pk>/delete/', views.doctor_delete, name='doctor_delete'),

    # Appointments
    path('appointments/',               views.appointment_list,   name='appointment_list'),
    path('appointments/new/',           views.appointment_create, name='appointment_create'),
    path('appointments/<str:pk>/edit/', views.appointment_edit,   name='appointment_edit'),
    path('appointments/<str:pk>/delete/', views.appointment_delete, name='appointment_delete'),

    # Billing
    path('billing/',               views.billing_list,   name='billing_list'),
    path('billing/new/',           views.billing_create, name='billing_create'),
    path('billing/<str:pk>/edit/', views.billing_edit,   name='billing_edit'),
    path('billing/<str:pk>/delete/', views.billing_delete, name='billing_delete'),

    # Inventory
    path('inventory/',               views.inventory_list,   name='inventory_list'),
    path('inventory/new/',           views.inventory_create, name='inventory_create'),
    path('inventory/<str:pk>/edit/', views.inventory_edit,   name='inventory_edit'),
    path('inventory/<str:pk>/delete/', views.inventory_delete, name='inventory_delete'),

    # Reports
    path('reports/appointments-by-patient/', views.report_appointments_by_patient, name='report_appt_patient'),
    path('reports/appointments-by-doctor/',  views.report_appointments_by_doctor,  name='report_appt_doctor'),
    path('reports/billing-history/',         views.report_billing_history_by_patient, name='report_billing_history'),
    path('reports/near-expiration/',         views.report_near_expiration,          name='report_near_expiration'),
    path('reports/unpaid-billings/',         views.report_unpaid_billings,          name='report_unpaid'),
]
