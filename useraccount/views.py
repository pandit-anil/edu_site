from django.shortcuts import render, redirect
from .models import CustomUser
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth import logout

def user_register(request):
    errors = {}
    form_data = {}

    if request.method == 'POST':
        data = request.POST
        name = data.get('name', '')
        username = data.get('email', '')
        phone_num = data.get('phone', '')
        password = data.get('password', '')
        con_password = data.get('con_password', '')

        # Validation
        if not name:
            errors['name'] = "Name is required"
        if not username:
            errors['email'] = "Email is required"
        elif CustomUser.objects.filter(username=username).exists():
            errors['email'] = "Email already exists"
        if not phone_num:
            errors['phone'] = "Phone number is required"
        if not password:
            errors['password'] = "Password is required"
        elif len(password) < 6:
            errors['password'] = "Password must be at least 6 characters long"
        if password != con_password:
            errors['con_password'] = "Passwords do not match"

        # If no errors, create user
        if not errors:
            CustomUser.objects.create_user(
                name=name,
                username=username,
                phone_num=phone_num,
                password=password,
            )
            messages.success(request, "Account created successfully")
            # return redirect('login')  # redirect to login page
            return render(request, 'user/register.html', {'errors': errors})
    return render(request, 'user/register.html', {'errors': errors})


# Login

def user_login(request):
    errors = {}
    email = request.POST.get('email')
    password = request.POST.get('password')

    if not email:
        errors['email'] = "Email is required"
    if not password:
        errors['password'] = "Password is required"

    # If no field errors, authenticate user
    if not errors:
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Logged in successfully")
            return redirect('index')  # change to your homepage
        else:
            errors['invalid'] = "Invalid email or password"

    return render(request, 'user/login.html', {'errors': errors})

#logout
def user_logout(request):
    logout(request)  # Logs out the user
    messages.success(request, "You have been logged out successfully.")
    return redirect('userlogin')  # Redirect to login page