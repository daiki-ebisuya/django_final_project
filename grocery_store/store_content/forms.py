from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordResetForm

class RegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    # is_staff = forms.BooleanField(required=False, label="Register as Staff")

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

class LoginForm(forms.Form):
    uname = forms.CharField(required=True,label="Enter username",widget=forms.TextInput(attrs={"class":"form-control","name":"uname","placeholder":"Enter username"}))
    password = forms.CharField(required=True,label="Enter Password", widget=forms.PasswordInput(attrs={"class":"form-control","name":"password","placeholder":"Enter Password"}))
    

    
