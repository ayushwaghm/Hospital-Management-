from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Patient, Appointment

class RegisterForm(UserCreationForm):
    email=forms.EmailField()
    class Meta:
        model=User
        fields=['username','email','password1','password2']

class PatientForm(forms.ModelForm):
    class Meta:
        model=Patient
        fields='__all__'

class AppointmentForm(forms.ModelForm):
    class Meta:
        model=Appointment
        fields='__all__'
        widgets={'appointment_date':forms.DateInput(attrs={'type':'date'})}
