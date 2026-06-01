from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('laptops/', views.laptops, name='laptops'),
    path('laptop/', views.laptop, name='laptop'),
    path('cart/', views.cart, name='cart'),
    path('cart/add/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/', views.update_cart, name='update_cart'),
    path('cart/buy/', views.buy_cart, name='buy_cart'),
    path('rate/', views.rate_laptop, name='rate_laptop'),
    path('subscribe/', views.subscribe_newsletter, name='subscribe'),
]
