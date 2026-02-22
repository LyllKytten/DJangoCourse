from lib2to3.fixes.fix_input import context

from django.http import HttpResponse
from django.shortcuts import render

import time

# Create your views here.
def home_view(request):
    return render(request, 'project/home.html')

def about_view(request):
    return render(request, 'project/about.html')

def services_view(request):
    return render(request, 'project/services.html')

def blog_view(request):
    return render(request, 'project/blog.html')

def admin_view(request):
    return render(request, 'project/admin.html')

# Годовые/месячные архивы
def year_2019_view(request):
    return render(request, 'project/2019.html')

def april_view(request):
    return render(request, 'project/april.html')

# Категории
def uncategorized_view(request):
    return render(request, 'project/uncategorized.html')

# Статьи/посты
def fritting_a_square_building_view(request):
    return render(request, 'project/fritting-a-square-building.html')

def groundbreaking_women_in_construction_view(request):
    return render(request, 'project/groundbreaking-women-in-construction.html')

def modern_extension_to_brick_house_view(request):
    return render(request, 'project/modern-extension-to-brick-house.html')

def tips_on_buying_a_fixer_upper_view(request):
    return render(request, 'project/tips-on-buying-a-fixer-upper.html')

def index(request):
    return HttpResponse('<a href="../home.html">Go to INDX</a>')

def index2(request):
    return render(request, 'course/index.html')

def sumThree(request, num1, num2, num3):
    return HttpResponse(f'<h1> Answer is : {num1 + num2 + num3}</h1>')

def test(request, username, age):
    return render(request, "course/test.html", {'username': username, 'age':age})

def profile(request):
    context = {
        'username' : 'Alice',
        'age' : 22,
        'location' : 'New York',
        'email' : 'alice@gmail.com',
        'bio' : 'Software Engineer',
        'mood' : 'depressijaaa'
    }

    return render(request, 'course/profile.html', context)

def check_usernanme(request):
    context = {
        'username' : 'Alice',
        'password' : 'password'
    }

    return render(request, 'course/check_username.html', context=context)

def user_andv(request, username):
    context = {
        'username' : username,
    }

    return render(request, 'course/check_username.html', context=context)

def friends(request):
    context = {
        'friends' : [
            {'name' : 'Alice', 'age' : 22},
            {'name' : 'Bob', 'age' : 23},
            {'name' : 'Charlie', 'age' : 24},
            {'name' : 'David', 'age' : 25},
            {'name' : 'Eve', 'age' : 26},
            {'name' : 'Frank', 'age' : 27},
            {'name' : 'John', 'age' : 28},
            {'name' : 'Joe', 'age' : 29},
        ]
    }

    return render(request, 'course/friends.html', context=context)

def product(request):
    context = {
        'products' : [
            {'id': 7, 'name': 'Шапка-ушанка Вани с LED-подсветкой', 'cost': '35$', 'description': 'Классическая ушанка с встроенными LED-лампочками, которые мигают в ритм музыке через Bluetooth. Идеально для зимних вечеринок или чтобы выделиться в толпе – теплая, стильная и с регулируемой яркостью для ночных прогулок.'},
            {'id': 8, 'name': 'Носки Вани с мемами', 'cost': '10$', 'description': 'Парные носки с принтами популярных мемов, которые светятся в темноте. Каждый носок рассказывает свою историю – от "This is fine" до котиков в космосе. Комфортные, из хлопка, и гарантируют улыбку каждый раз, когда снимаешь обувь.'},
            {'id': 9, 'name': 'Браслет Вани-трансформер', 'cost': '20$', 'description': 'Многофункциональный браслет, который превращается в USB-кабель, открывалку для бутылок и даже мини-фонарик. Стильный дизайн в пастельных тонах, идеален для фембоев или всех, кто любит гаджеты в аксессуарах – практичный и забавный.'},
            {'id': 10, 'name': 'Маска Вани с AR-фильтрами', 'cost': '28$', 'description': 'Маска для лица с QR-кодом, сканируя который в AR-приложении, видишь виртуальные ушки, хвостик или другие милые эффекты. Тканевая, многоразовая, с антибактериальной пропиткой – для маскарадов, селфи или просто чтобы добавить магии в повседневность.'},
            {'id': 11, 'name': 'Кружка Вани-термос с настроением', 'cost': '18$', 'description': 'Термокружка, которая меняет цвет в зависимости от температуры напитка и имеет встроенный дисплей с эмодзи, отражающими "настроение" (горячий – огонь, холодный – снежинка). Объем 400 мл, с крышкой – для кофе, чая или чтобы сделать утро веселее.'}
        ]
    }

    return render(request, 'course/store.html', context=context)

'''Создать страницу вывода информации о контактах пользователя 
(контактов штук 10 сделать)
Используя цикл и if вывести информацию о контактах, если контакт 
в сети, выводить что он в сети и основную информацию о нем 
(имя, телефон, в сети, и последние сообщения)
Если не в сети, то только 
имя, телефон и статус: "Не в сети" '''

def messanger(request):
    context = {
        'users' : [
            {'name': 'Bob', 'telephone': '+375 29 333 44 55', 'online': 'online', 'last_message': 'Алиса, да, я уже на финише. Завтра сдам отчет.'},
            {'name': 'Charlie', 'telephone': '+375 29 555 66 77', 'online': 'online', 'last_message': 'Эй, команда, кто-нибудь видел мой ноутбук в офисе?'},
            {'name': 'Dana', 'telephone': '+375 29 777 88 99', 'online': 'online', 'last_message': 'Боб, напомни, во сколько встреча с клиентом?'},
            {'name': 'Evan', 'telephone': '+375 29 999 00 11', 'online': 'online', 'last_message': 'Алиса, спасибо за помощь с кодом. Работает идеально!'},
            {'name': 'Fiona', 'telephone': '+375 29 222 33 44', 'online': 'online', 'last_message': 'Чарли, давай перезвонимся вечером по поводу бюджета.'},
            {'name': 'George', 'telephone': '+375 29 444 55 66', 'online': 'online', 'last_message': 'Дана, я обновил документ. Проверь, пожалуйста.'},
            {'name': 'Hannah', 'telephone': '+375 29 666 77 88', 'online': 'online', 'last_message': 'Эван, ты идешь на корпоратив в пятницу?'},
            {'name': 'Ian', 'telephone': '+375 29 888 99 00', 'online': 'online', 'last_message': 'Фиона, идея с маркетингом супер. Давай реализуем.'},
            {'name': 'Jenna', 'telephone': '+375 29 000 11 22', 'online': 'online', 'last_message': 'Джордж, не забудь про дедлайн по презентации.'},
            {'name': 'Kyle', 'telephone': '+375 29 111 22 33', 'online': 'online', 'last_message': 'Ханна, я взял твои заметки. Спасибо!'}
        ]
    }

    return render(request, 'course/messanger.html', context=context)