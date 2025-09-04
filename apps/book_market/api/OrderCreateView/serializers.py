from decimal import Decimal, ROUND_HALF_UP
from django.db import transaction
from rest_framework import serializers
from apps.book_market.models import OrderBook, OrderItem, Book
from apps.payment.models import Provider


class OrderItemInputSerializer(serializers.Serializer):
    book_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)


class SingleOrderInputSerializer(serializers.Serializer):
    order_type = serializers.ChoiceField(choices=OrderBook.OrderType.choices, required=False)
    items = OrderItemInputSerializer(many=True)


class OrderCreateSerializer(serializers.Serializer):
    orders = SingleOrderInputSerializer(many=True, write_only=True)

    def to_representation(self, instance):
        return {"id": instance.pk, "total_price": str(instance.total_amount)}

    def _merge_items(self, orders_payload):
        merged = {}
        for o in orders_payload:
            for it in o["items"]:
                bid = int(it["book_id"])
                qty = int(it["quantity"])
                merged[bid] = merged.get(bid, 0) + qty
        return merged

    def validate(self, attrs):
        orders = attrs.get("orders") or []
        if not orders:
            raise serializers.ValidationError({"orders": "Orders list is empty."})

        first_order_type = orders[0].get("order_type", OrderBook.OrderType.ElECTRON)
        attrs["_order_type"] = first_order_type

        all_book_ids = {int(it["book_id"]) for o in orders for it in o["items"]}
        found = set(Book.objects.filter(pk__in=all_book_ids).values_list("pk", flat=True))
        missing = [bid for bid in all_book_ids if bid not in found]
        if missing:
            raise serializers.ValidationError({"orders": f"Not found book_id(s): {missing}"})

        for o in orders:
            for it in o["items"]:
                if int(it["quantity"]) < 1:
                    raise serializers.ValidationError({"orders": "Quantity must be at least 1."})

        attrs["_merged_items"] = self._merge_items(orders)
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        request = self.context.get("request")
        user = request.user

        order_type = validated_data["_order_type"]
        merged_items = validated_data["_merged_items"]  # {book_id: total_qty}

        books = Book.objects.in_bulk(merged_items.keys())

        order = OrderBook.objects.create(
            user=user,
            order_type=order_type,
            status=OrderBook.Status.PENDING,
            total_amount=Decimal("0.00"),
        )

        batch = []
        for bid, qty in merged_items.items():
            book = books[bid]
            if book.price is None:
                raise serializers.ValidationError({"orders": f"book_id={book.pk} has no price"})
            price = Decimal(book.price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            batch.append(OrderItem(order=order, book=book, quantity=qty, price_snapshot=price))

        OrderItem.objects.bulk_create(batch)
        order.recalc_total()
        order.save(update_fields=["total_amount"])
        return order



class PaymentLinkRequestSerializer(serializers.Serializer):
    order_id = serializers.IntegerField()
    provider = serializers.ChoiceField(choices=Provider.choices)

    def validate(self, attrs):
        request = self.context.get("request")
        user = request.user

        try:
            order = OrderBook.objects.get(pk=attrs["order_id"], user=user)
        except OrderBook.DoesNotExist:
            raise serializers.ValidationError({"order_id": "Order not found."})

        if order.status in (OrderBook.Status.CANCELLED,):
            raise serializers.ValidationError("This order is cancelled.")
        if order.total_amount <= 0:
            raise serializers.ValidationError("Order amount must be greater than zero.")

        attrs["order"] = order
        return attrs


class PaymentLinkResponseSerializer(serializers.Serializer):
    payment_url = serializers.URLField()