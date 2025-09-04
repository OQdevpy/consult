from rest_framework import generics, permissions, response
from apps.payment.api_endpoints.order.OrderCreate.serializers import (
    OrderCreateSerializer,
)
from apps.payment.models import Order
from .serializers import OrderListSerializer, BookOrderListSerializer

from apps.book_market.models import OrderBook


class OrderListAPIView(generics.ListAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderListSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = None

    def get(self, request, *args, **kwargs):
        book_orders = OrderBook.objects.filter(user=request.user, status = 'paid').order_by('-created_at')
        service_orders = Order.objects.filter(user=request.user, is_paid=True).order_by('-created_at')

        data = {
            "book_orders": BookOrderListSerializer(book_orders, many=True).data,
            "service_orders": OrderListSerializer(service_orders, many=True).data,
        }

        return response.Response(data)
