from rest_framework import generics

from apps.book_market.models import OrderBook, OrderItem
from .serializers import OrderCreateSerializer, OrderReplaceItemsSerializer
from rest_framework.permissions import IsAuthenticated


class OrderCreateView(generics.CreateAPIView):
    queryset = OrderBook.objects.all()
    serializer_class = OrderCreateSerializer
    permission_classes = [IsAuthenticated]

    def get_serializer(self, *args, **kwargs):
        if isinstance(self.request.data, list):
            kwargs['many'] = True
        return super().get_serializer(*args, **kwargs)


class OrderItemUpdateAPIView(generics.UpdateAPIView):
    queryset = OrderItem.objects.select_related("order", "book")
    serializer_class = OrderReplaceItemsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return super().get_queryset().filter(user=self.request.user)