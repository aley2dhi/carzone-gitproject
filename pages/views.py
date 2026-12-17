from django.shortcuts import render
from .models import Team
from cars.models import Car
# Create your views here.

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
    return render(request, 'pages/contact.html')
