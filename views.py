from django.shortcuts import render
from .models import Restaurant

def restaurant_list(request):
    data = Restaurant.objects.all()
    return render(request, 'restaurant_list.html', {'data': data})