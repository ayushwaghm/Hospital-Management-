from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm,PatientForm,AppointmentForm
from .models import Patient,Appointment


def index(request):
    return render(request,'index.html')


def register_view(request):
    form=RegisterForm(request.POST or None)
    if form.is_valid():
        user=form.save()
        login(request,user)
        return redirect('dashboard')
    return render(request,'register.html',{'form':form})


def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            return redirect('dashboard')
        messages.error(request,'Invalid credentials')
    return render(request,'login.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    context={
        'patients':Patient.objects.count(),
        'appointments':Appointment.objects.count(),
        'recent_patients':Patient.objects.order_by('-id')[:5],
    }
    return render(request,'dashboard.html',context)

@login_required
def patient_list(request):
    return render(request,'patients.html',{'patients':Patient.objects.all()})

@login_required
def add_patient(request):
    form=PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('patients')
    return render(request,'patient_form.html',{'form':form})

@login_required
def edit_patient(request,pk):
    patient=get_object_or_404(Patient,pk=pk)
    form=PatientForm(request.POST or None,instance=patient)
    if form.is_valid():
        form.save()
        return redirect('patients')
    return render(request,'patient_form.html',{'form':form})

@login_required
def delete_patient(request,pk):
    get_object_or_404(Patient,pk=pk).delete()
    return redirect('patients')

@login_required
def appointments(request):
    return render(request,'appointments.html',{'appointments':Appointment.objects.select_related('patient')})

@login_required
def add_appointment(request):
    form=AppointmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('appointments')
    return render(request,'appointment_form.html',{'form':form})
