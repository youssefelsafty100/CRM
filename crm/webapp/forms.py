from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Info

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Username",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter username'})
    )
    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter password'})
    )
   


class CreatInfo(forms.ModelForm):
    class Meta:
        model = Info
        fields = ['fName', 'lName', 'weight',  'tall','price', 'addres', 'categories']
  


class UpdateInfo(forms.ModelForm):
    class Meta:
        model=Info
        fields = ['fName', 'lName', 'weight', 'price', 'tall', 'addres', 'categories']

  