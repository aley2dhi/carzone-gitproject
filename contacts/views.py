from django.shortcuts import render, redirect
from . models import Contact
from django.contrib import messages
from django.core.mail import send_mail
import resend
from django.contrib.auth.models import User
import logging
from django.conf import settings

# Create your views here.
logger = logging.getLogger(__name__)

def inquiry(request):
    if request.method == 'POST':
        car_id = request.POST.get('car_id')
        car_title = request.POST.get('car_title')
        user_id = request.POST.get('user_id')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        customer_need = request.POST.get('customer_need')
        city = request.POST.get('city')
        state = request.POST.get('state')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        message = request.POST.get('message')

        if request.user.is_authenticated:
            user_id = request.user.id
            has_contacted = Contact.objects.filter(car_id=car_id, user_id=user_id)
            if has_contacted:
                messages.error(request, 'You have already made an inquiry about this car. Please wait until we get back to you.')
                return redirect('/cars/'+car_id)

        contact = Contact(car_id=car_id, car_title=car_title, user_id=user_id,
        first_name=first_name, last_name=last_name, customer_need=customer_need,
        city=city, state=state, email=email, phone=phone, message=message)

        admin_info = User.objects.get(is_superuser=True)
        admin_email = admin_info.email
        # send_mail(
        #     "New Car inquiry",
        #     "You have a new inquiry for the car " + car_title + ". Please login to your admin panel for more info.",
        #     "aleyadhi@gmail.com",
        #     [admin_email],
        #     fail_silently=False,
        # )

        resend.api_key = settings.RESEND_API_KEY
        try:
            resend.Emails.send({
                "from": "onboarding@resend.dev",
                "to": [admin_email],
                "subject": f"New Car inquiry: {car_title}",
                "html": (
                    f"<p>New inquiry for <strong>{car_title}</strong></p>"
                    f"<p>Name: {first_name} {last_name}<br>"
                    f"Email: {email}<br>"
                    f"Phone: {phone}<br>"
                    f"Message: {message}</p>"
                ),
            })
        except Exception:
            logger.exception("Resend inquiry notification failed")

        contact.save()
        messages.success(request, 'Your request has been submitted, we will get back to you shortly.')
        return redirect('/cars/'+ car_id)
