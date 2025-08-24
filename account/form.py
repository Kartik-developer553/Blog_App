from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django import forms
from django.contrib.auth.forms import AuthenticationForm,UsernameField

class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=30,
        required=True,
        label="First Name",
        widget=forms.TextInput(attrs={'placeholder': 'First Name',"class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"})
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        label="Last Name",
        widget=forms.TextInput(attrs={'placeholder': 'Last Name',"class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"})
    )
    email = forms.EmailField(
        required=True,
        label="Email",
        widget=forms.EmailInput(attrs={'placeholder': 'Email',"class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"})
    )
    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            "placeholder": "Enter password",
            "class": "px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"
        })
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={
            "placeholder": "Confirm password",
            "class": "px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"
        })
    )
    class Meta:
        model=User
        fields=["first_name","last_name","email","username","password1","password2"]
        widgets={
            "username": forms.TextInput(attrs={"placeholder": "Username","class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"}),
        }

    # validation on each field 

    def clean_email(self):
        email=self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise ValidationError("This Email is already registered")
        return email
    def clean(self):
        cleaned_data = super().clean() # same as cleaned_data = self.cleaned_data
        fst=cleaned_data.get("first_name").strip()
        lst=cleaned_data.get("last_name").strip()
        if fst and lst and fst.lower() == lst.lower():
            raise ValidationError("First name and last name can't be the same.")
        return cleaned_data
class LoginForm(AuthenticationForm):
    username=UsernameField(required=True,widget=forms.TextInput(attrs={"placeholder":"Enter Username","class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"}))
    password=forms.CharField(required=True,strip=False,widget=forms.PasswordInput(attrs={"placeholder":"Enter password","class":"px-2 py-1 outline-none border border-gray-300 rounded-lg w-full"}))
    error_messages={
        "invalid_login": "Incorrect Username or Password",
        "inactive": "This account has been deactivated.",
    }
    def clean_password(self):
        password=self.cleaned_data.get("password")
        if len(password)<8:
            raise ValidationError("Password length must be greater then or equal to 8")
        return password