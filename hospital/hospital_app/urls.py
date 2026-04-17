from django.urls import path
from .import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.user_login, name='user_login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.add_department, name='add_department'),
    path('departments/edit/<int:id>/', views.edit_department, name='edit_department'),
    path('departments/delete/<int:id>/', views.delete_department, name='delete_department'),


    path('register/patient/', views.register_patient, name='register_patient'),
    path('patient-dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('patient/appointments/', views.patient_appointments, name='patient_appointments'),
    path('patient/profile/', views.patient_profile, name='patient_profile'),

    path('doctor-dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('doctors/', views.doctor_management, name='doctor_management'),
    path('doctors/add/', views.add_doctor, name='add_doctor'),
    path('doctors/delete/<int:id>/', views.delete_doctor, name='delete_doctor'),
    path('doctors/edit/<int:id>/', views.edit_item, name='edit_doctor'),
    path('logout/', views.user_logout, name='user_logout'),
    path('profile/', views.profile, name='profile'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    ]