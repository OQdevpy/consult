from decimal import Decimal, ROUND_HALF_UP
from apps.book_market.models import OrderBook, OrderItem, Book
from django.db import transaction
from rest_framework import serializers


class OrderItemInputSerializer(serializers.Serializer):
    book_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_book_id(self, value):
        if not Book.objects.filter(pk=value).exists():
            raise serializers.ValidationError("Book not found.")
        return value


class OrderItemSerializer(serializers.ModelSerializer):
    book_name = serializers.CharField(source="book.name", read_only=True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ["id", "book", "book_name", "quantity", "price_snapshot", "subtotal"]

    def get_subtotal(self, obj):
        return obj.subtotal


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True, write_only=True)

    class Meta:
        model = OrderBook
        fields = ['order_type', 'items']

    def validate(self, attrs):
        items = attrs['items']
        if not items:
            raise serializers.ValidationError("No items available.")

        seen = set()
        for item in items:
            bid = item['book_id']
            if bid in seen:
                raise serializers.ValidationError("Duplicate book.")
            seen.add(bid)

        book_ids = [it["book_id"] for it in items]
        found = set(Book.objects.filter(pk__in=book_ids).values_list('pk', flat=True))
        missing = [bid for bid in book_ids if bid not in found]
        if missing:
            raise serializers.ValidationError({"items": f"Not found book_id(s): {missing}"})

        return attrs

    @transaction.atomic
    def create(self, validated_data):
        request = self.context.get('request')
        user = request.user

        items_data = validated_data.pop('items')
        order = OrderBook.objects.create(
            user=user,
            order_type=validated_data.get('order_type',OrderBook.OrderType.ElECTRON),
            status=OrderBook.Status.PENDING,
            total_amount=Decimal("0.00"),
        )

        book_ids = [it["book_id"] for it in items_data]
        books = Book.objects.in_bulk(book_ids)
        order_items = []

        for item in items_data:
            book = books[item["book_id"]]
            quantity = item["quantity"]

            price = getattr(book, "price", None)

            if price is None:
                raise serializers.ValidationError({"items": f"book_id={book.pk} price yo‘q"})

            price = (Decimal(price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))

            order_items.append(OrderItem(
                order=order,
                book=book,
                quantity=quantity,
                price_snapshot=price,
            ))

        OrderItem.objects.bulk_create(order_items)

        order.recalc_total()
        order.save(update_fields=["total_amount"])

        return order

    def to_representation(self, instance):
        data = {
            "id": instance.pk,
            "status": instance.status,
            "order_type": instance.order_type,
            "total_amount": str(instance.total_amount),
            "items": OrderItemSerializer(instance.items.select_related('book'), many=True).data,
            "created_at": instance.created_at,
        }
        return data

# serializers.py
from decimal import Decimal, ROUND_HALF_UP
from django.db import transaction
from rest_framework import serializers
from .models import OrderBook, OrderItem, Book

class OrderItemInputSerializer(serializers.Serializer):
    book_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_book_id(self, value):
        if not Book.objects.filter(pk=value).exists():
            raise serializers.ValidationError("Book not found.")
        return value


class OrderReplaceItemsSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True, write_only=True)

    class Meta:
        model = OrderBook
        fields = ["order_type", "items"]

    def validate(self, attrs):
        items = attrs.get("items", [])
        if not items:
            raise serializers.ValidationError("No items available.")


        seen = set()
        for it in items:
            bid = it["book_id"]
            if bid in seen:
                raise serializers.ValidationError("Duplicate book.")
            seen.add(bid)

        book_ids = [it["book_id"] for it in items]
        found = set(Book.objects.filter(pk__in=book_ids).values_list("pk", flat=True))
        missing = [bid for bid in book_ids if bid not in found]
        if missing:
            raise serializers.ValidationError({"items": f"Not found book_id(s): {missing}"})

        return attrs

    def to_representation(self, instance):
        return {
            "id": instance.pk,
            "status": instance.status,
            "order_type": instance.order_type,
            "total_amount": str(instance.total_amount),
            "items": OrderItemSerializer(instance.items.select_related("book"), many=True).data,
            "created_at": instance.created_at,
        }

    @transaction.atomic
    def update(self, instance: OrderBook, validated_data):
        if instance.status in (OrderBook.Status.PAID, OrderBook.Status.CANCELLED):
            raise serializers.ValidationError("This order cannot be modified in its current status.")

        instance = OrderBook.objects.select_for_update().get(pk=instance.pk)

        if "order_type" in validated_data:
            instance.order_type = validated_data["order_type"]

        items_data = validated_data["items"]

        instance.items.all().delete()

        book_ids = [it["book_id"] for it in items_data]
        books = Book.objects.in_bulk(book_ids)
        order_items = []

        for it in items_data:
            book = books[it["book_id"]]
            qty = int(it["quantity"])

            price = getattr(book, "price", None)
            if price is None:
                raise serializers.ValidationError({"items": f"book_id={book.pk} has no price"})

            price = Decimal(price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

            order_items.append(OrderItem(
                order=instance,
                book=book,
                quantity=qty,
                price_snapshot=price,
            ))

        OrderItem.objects.bulk_create(order_items)

        instance.recalc_total()
        instance.save(update_fields=["order_type", "total_amount"])

        return instance
