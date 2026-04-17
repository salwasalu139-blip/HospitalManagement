from django import forms
from .models import Doctor, Patient

class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter username'
        })
    )
    
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter password'
        })
    )
class PatientRegistrationForm(forms.ModelForm):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Patient
        fields = ['phone', 'age', 'gender', 'address']

class DoctorForm(forms.ModelForm): 

    class Meta:
        model = Doctor
        fields = ['name','department', 'specialization', 'phone', 'experience', 'image']