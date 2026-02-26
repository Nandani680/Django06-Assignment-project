
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about_us(request):
    return render(request, 'about.html')

def categories(request):
    return render(request, 'categories.html')