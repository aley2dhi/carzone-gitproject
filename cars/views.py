from django.shortcuts import render, get_object_or_404
from .models import Car
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
# Create your views here.

def cars(request):
    cars = Car.objects.order_by('-created_date')
    all_models = cars.order_by('model').values_list('model', flat=True).distinct()
    all_cities = cars.order_by('city').values_list('city', flat=True).distinct()
    all_years = cars.order_by('year').values_list('year', flat=True).distinct()
    all_body_style = cars.order_by('body_style').values_list('body_style', flat=True).distinct()

    paginator = Paginator(cars, 2)
    page = request.GET.get('page')
    paged_cars = paginator.get_page(page)
    data = {
        'cars': paged_cars,
        'all_models': all_models,
        'all_cities': all_cities,
        'all_years': all_years,
        'all_body_style': all_body_style,
    }
    return render(request, 'cars/cars.html', data)

def car_detail(request, id):
    car_detail = get_object_or_404(Car, id=id)

    data = {
        'car_detail': car_detail,
    }
    return render(request, 'cars/car_detail.html', data)

def search(request):
    cars = Car.objects.order_by('-created_date')
    all_models = cars.order_by('model').values_list('model', flat=True).distinct()
    all_cities = cars.order_by('city').values_list('city', flat=True).distinct()
    all_years = cars.order_by('year').values_list('year', flat=True).distinct()
    all_body_style = cars.order_by('body_style').values_list('body_style', flat=True).distinct()
    all_transmission = cars.order_by('transmission').values_list('transmission', flat=True).distinct()

    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            cars = cars.filter(description__icontains=keyword)

    if 'model' in request.GET:
        model = request.GET['model']
        if model:
            cars = cars.filter(model__iexact=model)

    if 'city' in request.GET:
        city = request.GET['city']
        if city:
            cars = cars.filter(city__iexact=city)

    if 'year' in request.GET:
        year = request.GET['year']
        if year:
            cars = cars.filter(year__iexact=year)

    if 'body_style' in request.GET:
        body_style = request.GET['body_style']
        if body_style:
            cars = cars.filter(body_style__iexact=body_style)

    min_price = request.GET.get('min_price', 0)
    max_price = request.GET.get('max_price', 150000)

    cars = cars.filter(price__gte=min_price, price__lte=max_price)

    data = {
        'cars': cars,
        'all_models': all_models,
        'all_cities': all_cities,
        'all_years': all_years,
        'all_body_style': all_body_style,
        'all_transmission': all_transmission,
    }

    return render(request, 'cars/search.html', data)
