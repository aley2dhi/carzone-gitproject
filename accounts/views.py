from django.shortcuts import render, redirect, get_object_or_404
from cars.models import Car
from contacts.models import Contact
from django.contrib.auth.models import User
from django.contrib import messages, auth
from django.contrib.auth.decorators import login_required
from django.conf import settings

# Create your views here.

def login(request):
    print(settings.SECRET_KEY)
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        print(email, password)
        user_obj = User.objects.filter(email__iexact=email).first()
        user = auth.authenticate(
            request,
            username=user_obj.username if user_obj else '',
            password=password,
        )

        if user is not None:
            auth.login(request, user)
            messages.info(request, 'You are now logged in')
            return redirect('dashboard')

        messages.error(request, 'Email or Password is Wrong!')
        return redirect('login')

    return render(request, 'accounts/login.html')

def register(request):
    if request.method == "POST":
        firstname = request.POST['firstname']
        lastname = request.POST['lastname']
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        login_after_register = request.POST.get('login_after_register')

        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username is exists!')
                return redirect('register')
            else:
                if User.objects.filter(email=email).exists():
                    messages.error(request, 'Email is exists!')
                    return redirect('register')
                else:
                    user = User.objects.create_user(first_name=firstname, last_name=lastname, username=username, email=email, password=password)
                    messages.success(request, 'User created successful')
                    if login_after_register:
                        auth.login(request, user)
                        messages.info(request, 'You are now logged in')
                        return redirect('dashboard')
                    else:
                        return redirect('register')
        else:
            messages.error(request,'Password is not match!')
            return redirect('register')

    return render(request, 'accounts/register.html')

def logout(request):
    if request.method == 'POST':
        auth.logout(request)
        return redirect('home')
    return redirect('home')

@login_required(login_url = 'login')
def dashboard(request):
    car_ids = Contact.objects.filter(user_id=request.user.id).values_list('car_id', flat=True)
    user_inquiries = Car.objects.filter(id__in=car_ids).only('id', 'car_title', 'city', 'price')

    data = {
        'user_inquiries': user_inquiries,
    }
    return render(request, 'accounts/dashboard.html', data)
