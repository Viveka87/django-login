from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User # Import the User model
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.
def testview(request):
    return HttpResponse("<h1>Welcome to TestView</h1>")

def register_view(request):
    if request.method == "POST":
        # 1. Get data from the form
        uname = request.POST.get('username')
        uemail = request.POST.get('email')
        upass = request.POST.get('password')

        # 2. Basic Validation: Check if username already exists
        if User.objects.filter(username=uname).exists():
            return render(request, 'accounts/register.html', {'error': 'Username already taken'})

        # 3. Create the user and SAVE to MySQL
        # We use create_user (not create) because it hashes the password!
        user = User.objects.create_user(username=uname, email=uemail, password=upass)
        user.save()

        # 4. Redirect to login page after success
        return redirect('login') 
    return render(request, 'accounts/register.html')

def login_view(request):
    if request.method == "POST":
        # 1. Get data from the login form
        uname = request.POST.get('username')
        upass = request.POST.get('password')

        # 2. Check if this user exists and password matches
        # Note: authenticate() handles the password hashing check for you!
        user = authenticate(request, username=uname, password=upass)

        if user is not None:
            # 3. If user is valid, start the session
            login(request, user)
            return redirect('dashboard') # Redirect to a success page
        else:
            # 4. If invalid, stay on page and show error
            return render(request, 'accounts/login.html', {'error': 'Invalid Username or Password'})

    return render(request, 'accounts/login.html')
    return render(request, 'accounts/register.html')
@login_required # This prevents logged-out users from seeing this page
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')


def logout_view(request):
    logout(request)
    return redirect('login')

