from django.shortcuts import render
from .models import Laptop, People, Delivery

def home(request):
    items = Laptop.objects.all()
    return render(request, 'lab3/home.html', {'items': items})


def laptops(request):
    category = request.GET.get('category')
    laptops = Laptop.objects.all()

    if category:
        laptops = Laptop.objects.filter(category__categ=category)

    return render(request, 'lab3/laptops.html', {'items': laptops})

def laptop(request):
    laptop_id = request.GET.get('id')

    item = Laptop.objects.filter(id=laptop_id).first()
    return render(request, 'lab3/laptop.html', {'item': item})