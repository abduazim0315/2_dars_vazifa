from django.shortcuts import render

cars = [
    {'id': 1, 'name': 'Tesla', 'price': 45000},
    {'id': 2, 'name': 'BMW', 'price': 62000},
    {'id': 3, 'name': 'Chevrolet', 'price': 28000},
    {'id': 4, 'name': 'Hyundai', 'price': 37000},
]

def all_cars(request):
    return render(request, 'cars/all.html', {'cars': cars})

def one_car(request, id):
    car = None
    for c in cars:
        if c['id'] == id:
            car = c
            break
    return render(request, 'cars/one.html', {'car': car})

def about(request):
    return render(request, 'cars/about.html', {
        'name': 'AutoMarket',
        'address': 'Toshkent',
        'phone': '+998 90 123 45 67',
        'email': 'info@automarket.uz'
    })