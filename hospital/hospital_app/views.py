from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout 
from .models import User, department, Doctor, Patient, Appointment, Prescription
from .forms import DoctorForm, LoginForm
from django.shortcuts import get_object_or_404
from .forms import PatientRegistrationForm
import random
import string
from django.contrib import messages 
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now



def home(request):
    return render(request, 'home.html')


def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        print("username:", username)
        password = request.POST.get('password')
        print("password:", password)

        user = authenticate(request, username=username, password=password)
        print(user)
        print(user.role if user else "No user")
        if user is not None:
            login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard') 
            elif user.role == 'doctor':
                return redirect('doctor_dashboard')  # change to your doctor dashboard/home
            else:  # change to your dashboard/home
                return redirect('patient_dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'loginpage.html')

@login_required
def admin_dashboard(request):
    return render(request, 'admindashboard.html')

@login_required
def doctor_dashboard(request):
    return render(request, 'doctor_dashboard.html')

@login_required
def patient_dashboard(request):
    patient = Patient.objects.get(user=request.user)

    # Total appointments
    total_appointments = Appointment.objects.filter(patient=patient).count()

    # Upcoming appointments (date >= today)
    upcoming_appointments = Appointment.objects.filter(
        patient=patient,
        date__gte=now().date()
    ).count()

    # Doctors consulted (unique doctors)
    doctors_consulted = Appointment.objects.filter(
        patient=patient
    ).values('doctor').distinct().count()
    recent_appointments = Appointment.objects.filter(
        patient=patient
    ).order_by('-date', '-time')[:5]

    context = {
        'total_appointments': total_appointments,
        'upcoming_appointments': upcoming_appointments,
        'doctors_consulted': doctors_consulted,
        'recent_appointments': recent_appointments,
    }


    return render(request, 'patient_dashboard.html', context)




# LIST + SEARCH
def department_list(request):
    query = request.GET.get('q')
    
    if query:
        departments = department.objects.filter(name__icontains=query)
    else:
        departments = department.objects.all()
    
    return render(request, 'department_list.html', {'departments': departments})


# ADD
@login_required
def add_department(request):
    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')

        department.objects.create(name=name, description=description)
        return redirect('department_list')

    return render(request, 'add_department.html')


# EDIT
@login_required
def edit_department(request, id):
    dept = get_object_or_404(department, id=id)

    if request.method == "POST":
        dept.name = request.POST.get('name')
        dept.description = request.POST.get('description')
        dept.save()
        messages.success(request, "Department updated successfully.")
        return redirect('department_list')

    return render(request, 'edit_department.html', {'dept': dept})


# DELETE
@login_required
def delete_department(request, id):
    dept = get_object_or_404(department, id=id)
    dept.delete()
    return redirect('department_list')

def register_patient(request):
    if request.method == "POST":
        form = PatientRegistrationForm(request.POST)
        
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            # Create User
            user = User.objects.create_user(
                username=username, password=password, role='patient')

            # Create Patient
            patient = form.save(commit=False)
            patient.user = user
            patient.save()
            messages.success(request, "Registration successful. Please log in.")

            return redirect('user_login')  # redirect to login page
    else:
        form = PatientRegistrationForm()

    return render(request, 'patient_register.html', {'form': form})

@login_required
def patient_appointments(request):
    patient = request.user.patient   # logged-in patient

    appointments = Appointment.objects.filter(patient=patient)

    return render(request, 'patient_appointments.html', {
        'appointments': appointments
    })

@login_required
def patient_profile(request):
    patient = request.user.patient

    return render(request, 'patient_profile.html', {
        'patient': patient
    })

@login_required
def doctor_management(request):
    doctors = Doctor.objects.all()

    return render(request, 'doctor_management.html', {
        'doctors': doctors
    })



def generate_username(name, department, phone):
    return (
        name[-4:].lower() +
        department[-4:].lower() +
        phone[-4:]
    )


def generate_password(length=8):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

@login_required
def add_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST, request.FILES)
        if form.is_valid():
            data = form.cleaned_data
            department_name = data['department'].name if data['department'] else 'nodept'
            username = generate_username(
                data['name'],
                department_name,
                data['phone']
            )

            # Ensure unique username
            if User.objects.filter(username=username).exists():
                form.add_error(None, "Username already exists")
            else:
                password = generate_password()

                # Create User
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    role='doctor'
                )

                # Create Doctor
                doctor = form.save(commit=False)
                doctor.user = user
                doctor.save()
                messages.success(request, f"Doctor added successfully. Username: {username}, Password: {password}")
                return redirect('doctor_management')
    else:
        form = DoctorForm()

    return render(request, 'add_doctor.html', {'form': form})

@login_required
def delete_doctor(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    print(doctor)


    doctor.delete()
    messages.success(request, "Doctor deleted successfully.")

    return redirect('doctor_management')

@login_required
def edit_item(request, id):
    item = get_object_or_404(Doctor, id=id)
    form= DoctorForm(instance=item)    
    if request.method == "POST":
        form = DoctorForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Doctor updated successfully.")
            return redirect('doctor_management')

    return render(request, 'edit.html', {'form': form, 'item': item})

@login_required

def user_logout(request):
    logout(request)
    return redirect('user_login')  # redirect to your login page

@login_required
def profile(request):
    doctor = Doctor.objects.filter(user=request.user).first()
    print(doctor)
    return render(request, 'profile.html', {'doctor': doctor})

@login_required
def book_appointment(request):

    doctors = Doctor.objects.all()

    if request.method == "POST":
        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time')

        doctor = Doctor.objects.get(id=doctor_id)
        patient = Patient.objects.get(user=request.user)

        # Check already booked (because of unique_together)
        if Appointment.objects.filter(doctor=doctor, date=date, time=time).exists():
            messages.error(request, "This slot is already booked!")
            return redirect('book_appointment')

        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            date=date,
            time=time
        )

        messages.success(request, "Appointment booked successfully!")
        return redirect('patient_appointments')

    return render(request, 'book_appointment.html', {'doctors': doctors})
