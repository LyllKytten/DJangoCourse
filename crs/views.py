from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_view(request):
    return render(request, 'home.html')

def about_view(request):
    return render(request, 'about.html')

def services_view(request):
    return render(request, 'services.html')

def blog_view(request):
    return render(request, 'blog.html')

def admin_view(request):
    return render(request, 'admin.html')

# Годовые/месячные архивы
def year_2019_view(request):
    return render(request, '2019.html')

def april_view(request):
    return render(request, 'april.html')

# Категории
def uncategorized_view(request):
    return render(request, 'uncategorized.html')

# Статьи/посты
def fritting_a_square_building_view(request):
    return render(request, 'fritting-a-square-building.html')

def groundbreaking_women_in_construction_view(request):
    return render(request, 'groundbreaking-women-in-construction.html')

def modern_extension_to_brick_house_view(request):
    return render(request, 'modern-extension-to-brick-house.html')

def tips_on_buying_a_fixer_upper_view(request):
    return render(request, 'tips-on-buying-a-fixer-upper.html')

def index(request):
    return HttpResponse('<a href="../home.html">Go to INDX</a>')

def index2(request):
    return render(request, 'index.html')

def sumThree(request, num1, num2, num3):
    return HttpResponse(f'<h1> Answer is : {num1 + num2 + num3}</h1>')
def test(request, username, age):
    return render(request, "test.html", {'username': username, 'age':age})