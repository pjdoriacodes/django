# books/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import logout, login
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Landing page
def home(request):
    return render(request, 'books/landing.html')  # Your updated landing page

# Register view
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! You can now log in.")
            return redirect('login')  # Redirect to login page after registration
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

# Custom login view
def custom_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            # Redirect admin to admin dashboard
            if user.is_superuser:
                return redirect('admin-dashboard')
            else:
                return redirect('home')  # regular user goes to landing page
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

# Logout view with message (for SweetAlert)
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('home')  # Redirect to landing page