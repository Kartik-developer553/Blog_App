from django.shortcuts import render,redirect
from django.http import HttpResponse
from .form import RegistrationForm,LoginForm
from django.contrib.auth import login,logout
# Create your views here.
def registration(request):
    if request.user.is_authenticated:
        return redirect("allpost")
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        print(form.is_valid())
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistrationForm()
    return render(request, "account/register.html", {"form": form})

def auth_login(request):
    if request.user.is_authenticated:
        return redirect("allpost")
    
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("allpost")
    else:
        form = LoginForm()
    
    return render(request, "account/login.html", {"form": form})

def auth_logout(request):
    logout(request)
    return redirect("login")
