from django.shortcuts import render,redirect
from .models import Team
from cars.models import Car
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.contrib import messages
import resend
import logging
from django.conf import settings


# Create your views here.
logger = logging.getLogger(__name__)

def home(request):
    teams = Team.objects.all()
    featured_cars = Car.objects.order_by('-created_date').filter(is_featured=True)
    all_cars = Car.objects.order_by('-created_date')
    all_models = all_cars.order_by('model').values_list('model', flat=True).distinct()
    all_cities = all_cars.order_by('city').values_list('city', flat=True).distinct()
    all_years = all_cars.order_by('year').values_list('year', flat=True).distinct()
    all_body_style = all_cars.order_by('body_style').values_list('body_style', flat=True).distinct()

    data = {
    'teams': teams,
    'featured_cars': featured_cars,
    'all_cars': all_cars,
    'all_models': all_models,
    'all_cities': all_cities,
    'all_years': all_years,
    'all_body_style': all_body_style,
    }
    return render(request, 'pages/home.html', data)

def about(request):
    teams = Team.objects.all()
    data = {
        'teams': teams,
    }
    return render(request, 'pages/about.html', data)

def services(request):
    return render(request, 'pages/services.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject', '')
        phone = request.POST.get('phone', '')
        message = request.POST.get('message', '')

        email_subject = 'You have a new message from Carzone website regarding ' + subject
        message_body = 'Name: ' + name + '. Email: ' + email + '. Phone: ' + phone + '. Message: ' + message

        admin_info = User.objects.get(is_superuser=True)
        admin_email = admin_info.email

        # send_mail(
        #     email_subject,
        #     message_body,
        #     "aleyadhi@gmail.com",
        #     [admin_email],
        #     fail_silently=False,
        # )

        resend.api_key = settings.RESEND_API_KEY
        try:
            resend.Emails.send({
                "from": "onboarding@resend.dev",
                "to": [admin_email],
                "subject": email_subject,
                "html": (
                    f"<p style='font-size: 36px;' >Name: {name}<br>"
                    f"Email: {email}<br>"
                    f"Phone: {phone}<br>"
                    f"Message: {message}</p>"
                ),
            })
        except Exception:
            logger.exception("Resend inquiry notification failed")

        messages.success(request, 'Thank you for contacting us. We will get back to you shortly.')
        return redirect('contact')

    return render(request, 'pages/contact.html')
