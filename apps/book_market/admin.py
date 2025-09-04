from django.contrib import admin
from .models import Book, OrderBook, OrderItem

# Register your models here.


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')


@admin.register(OrderBook)
class OrderBookAdmin(admin.ModelAdmin):
    pass


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    pass