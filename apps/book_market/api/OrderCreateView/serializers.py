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


class SingleOrderInputSerializer(serializers.Serializer):
    order_type = serializers.ChoiceField(choices=OrderBook.OrderType.choices, required=False)
    items = OrderItemInputSerializer(many=True)

    def validate(self, attrs):
        items = attrs.get('items', [])
        if not items:
            raise serializers.ValidationError("No items available.")

        seen = set()
        for it in items:
            bid = it['book_id']
            if bid in seen:
                raise serializers.ValidationError("Duplicate book.")
            seen.add(bid)

        book_ids = [it["book_id"] for it in items]
        found = set(Book.objects.filter(pk__in=book_ids).values_list('pk', flat=True))
        missing = [bid for bid in book_ids if bid not in found]
        if missing:
            raise serializers.ValidationError({"items": f"Not found book_id(s): {missing}"})

        return attrs


class OrderItemSerializer(serializers.ModelSerializer):
    book_name = serializers.CharField(source="book.name", read_only=True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ["id", "book", "book_name", "quantity", "price_snapshot", "subtotal"]

    def get_subtotal(self, obj):
        return obj.subtotal


class OrdersBulkCreateSerializer(serializers.Serializer):
    orders = SingleOrderInputSerializer(many=True, write_only=True)
    results = serializers.ListField(read_only=True)

    def to_representation(self, instance):
        data = []
        for order in instance:
            items_qs = order.items.select_related('book')
            data.append({
                "id": order.pk,
                "status": order.status,
                "order_type": order.order_type,
                "total_amount": str(order.total_amount),
                "items": OrderItemSerializer(items_qs, many=True).data,
                "created_at": order.created_at,
            })
        return {"results": data}

    @transaction.atomic
    def create(self, validated_data):
        request = self.context.get('request')
        user = request.user

        orders_payload = validated_data["orders"]

        all_book_ids = set()
        for o in orders_payload:
            for it in o["items"]:
                all_book_ids.add(it["book_id"])
        books = Book.objects.in_bulk(all_book_ids)  # {id: Book}

        created_orders = []

        for o in orders_payload:
            order_type = o.get("order_type", OrderBook.OrderType.ElECTRON)
            items_data = o["items"]

            order = OrderBook.objects.create(
                user=user,
                order_type=order_type,
                status=OrderBook.Status.PENDING,
                total_amount=Decimal("0.00"),
            )

            order_items = []
            for it in items_data:
                book = books.get(it["book_id"])
                if not book:
                    raise serializers.ValidationError({"items": f"book_id={it['book_id']} not found"})

                price = getattr(book, "price", None)
                if price is None:
                    raise serializers.ValidationError({"items": f"book_id={book.pk} price yo‘q"})

                price = Decimal(price).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
                qty = int(it["quantity"])

                order_items.append(OrderItem(
                    order=order,
                    book=book,
                    quantity=qty,
                    price_snapshot=price,
                ))

            OrderItem.objects.bulk_create(order_items)

            order.recalc_total()
            order.save(update_fields=["total_amount"])

            created_orders.append(order)

        return created_orders