from django.contrib import admin
from .models import Prescription, User, department, Doctor, Patient, Appointment

# Register your models here.
admin.site.register(User)
admin.site.register(department)
admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(Appointment)
admin.site.register(Prescription)