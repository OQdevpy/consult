from rest_framework import serializers

from apps.payment.models import Order
from apps.book_market.models import OrderBook


class OrderListSerializer(serializers.ModelSerializer):
    payment_url = serializers.SerializerMethodField()
    service = serializers.CharField(source='service.name_uz')

    class Meta:
        model = Order
        fields = ["id", "service", 'provider', "payment_url"]

    def get_payment_url(self, obj: Order):
        return obj.get_payment_url()
    

class BookOrderListSerializer(serializers.ModelSerializer):
    items = serializers.SerializerMethodField()
    payment_url = serializers.SerializerMethodField()

    class Meta:
        model = OrderBook
        fields = ["id", "total_amount", "status", "order_type", "items", "payment_url"]

    def get_items(self, obj: OrderBook):
        return [
            {
                "id": item.id,
                "book": {
                    "id": item.book.id,
                    "name": item.book.name,
                    "price": item.book.price,
                    "image_url": item.book.image_url.url if item.book.image_url else None,
                    "description": item.book.description,
                    "year": item.book.year,
                },
                "quantity": item.quantity,
                "price_snapshot": item.price_snapshot,
                "subtotal": item.subtotal,
            }
            for item in obj.items.all()
        ]

    def get_payment_url(self, obj: OrderBook):
        return obj.get_payment_url()