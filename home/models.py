from django.db import models
from django.contrib.auth.models import User

class Patient(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    name=models.CharField(max_length=120)
    age=models.PositiveIntegerField()
    gender=models.CharField(max_length=20)
    zipcode=models.CharField(max_length=10)
    disease=models.CharField(max_length=255)
    admitted_on=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name

class Appointment(models.Model):
    patient=models.ForeignKey(Patient,on_delete=models.CASCADE)
    doctor=models.CharField(max_length=120)
    appointment_date=models.DateField()
    notes=models.TextField(blank=True)

    def __str__(self):
        return f'{self.patient.name} - {self.doctor}'
