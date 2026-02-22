from django.urls import path
from .views import *

urlpatterns = [
    path('home.html', home_view, name='home'),
    path('about.html', about_view, name='about'),
    path('services.html', services_view, name='services'),
    path('blog.html', blog_view, name='blog'),
    path('admin.html', admin_view, name='admin'),
    path('2019.html', year_2019_view, name='year_2019'),
    path('april.html', april_view, name='april'),
    path('uncategorized.html', uncategorized_view, name='uncategorized'),
    path('fritting-a-square-building.html', fritting_a_square_building_view, name='fritting_square_building'),
    path('groundbreaking-women-in-construction.html', groundbreaking_women_in_construction_view,
         name='women_in_construction'),
    path('modern-extension-to-brick-house.html', modern_extension_to_brick_house_view, name='modern_extension'),
    path('tips-on-buying-a-fixer-upper.html', tips_on_buying_a_fixer_upper_view, name='fixer_upper_tips'),
    path('index/', index, name='index'),
    path('index.html', index2, name='index2'),
    path('test/<str:username>/<int:age>', test, name='test'),
    path('sum3/<int:num1>/<int:num2>/<int:num3>', sumThree, name='sum3'),
    path('profile', profile, name='profile'),
    path('check_usernmae.html', check_usernanme, name='check_usernanme'),
    path('check_usernanme/<str:username>', user_andv, name='check_usernanme'),
    path('friends.html', friends, name='friends'),
    path('store.html', product, name='products'),
    path('messanger.html', messanger, name='messanger'),
]