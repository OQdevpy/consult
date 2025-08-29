from rest_framework import serializers
from apps.book_market.models import OrderBook, OrderItem


class OrderItemReadSerializer(serializers.ModelSerializer):
    book_name = serializers.CharField(source="book.name", read_only=True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ["id", "book", "book_name", "quantity", "price_snapshot", "subtotal"]

    def get_subtotal(self, obj):
        return obj.subtotal


class OrderReadSerializer(serializers.ModelSerializer):
    items = OrderItemReadSerializer(many=True, read_only=True)

    class Meta:
        model = OrderBook
        fields = ["id", "user", "order_type", "status", "total_amount", "items"]
        read_only_fields = ["user", "status", "total_amount", "items"]
