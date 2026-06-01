from django.contrib import admin
from .models import Laptop, People, Delivery, Category, Rating, NewsletterSubscriber

@admin.register(Laptop)
class LaptopAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'image', 'descriptLaptop', 'characterLaptop', 'category', 'created_at', 'updated_at', 'id')

@admin.register(People)
class PeopleAdmin(admin.ModelAdmin):
    list_display = ('nickname', 'email', 'descriptUser', 'created_at', 'updated_at')

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('people', 'laptop', 'quantity', 'created_at', 'updated_at')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('categ',)


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('laptop', 'score', 'session_key', 'created_at')


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_at')