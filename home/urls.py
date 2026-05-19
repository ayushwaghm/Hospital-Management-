from django.urls import path
from . import views
urlpatterns=[
 path('',views.index,name='home'),
 path('register/',views.register_view,name='register'),
 path('login/',views.login_view,name='login'),
 path('logout/',views.logout_view,name='logout'),
 path('dashboard/',views.dashboard,name='dashboard'),
 path('patients/',views.patient_list,name='patients'),
 path('patients/add/',views.add_patient,name='add_patient'),
 path('patients/edit/<int:pk>/',views.edit_patient,name='edit_patient'),
 path('patients/delete/<int:pk>/',views.delete_patient,name='delete_patient'),
 path('appointments/',views.appointments,name='appointments'),
 path('appointments/add/',views.add_appointment,name='add_appointment'),
]
