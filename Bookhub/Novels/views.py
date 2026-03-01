from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about_us(request):
    return render(request, 'about.html')

def categories(request):
    return render(request, 'categories.html')

def error(request):
    return render(request, 'error.html')

def discounts(request):   
    return render(request, 'discounts.html')

def book_detail(request):
    return render(request, 'book_detail.html')

def login(request):   
    return render(request, 'login.html')

def contact(request):
    return render(request,'contact.html')

def category_view(request, category_name):
    return render(request, 'category_view.html', {'category': category_name})