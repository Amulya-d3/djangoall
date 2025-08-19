from django.shortcuts import render, redirect  
from .forms import RegisterForm  
from django.contrib.auth import login  
from django.contrib import messages  
from django.contrib.auth.decorators import login_required  

def register_view(request):  
    if request.user.is_authenticated:  # Redirect if already logged in
        return redirect("home")  

    if request.method == "POST":  
        form = RegisterForm(request.POST)  
        if form.is_valid():  
            user = form.save()  
            login(request, user)  
            messages.success(request, "Registration successful!")  
            return redirect("home")  
        else:  
            messages.error(request, "There was an error with your registration.")  
    else:  
        form = RegisterForm()  

    return render(request, "login/register.html", {"form": form})  

@login_required  # Ensures only logged-in users can access the home page
def home_view(request):  
    return render(request, "login/home.html")  
 
# Create your views here.
