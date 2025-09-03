from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .serializers import OrderReadSerializer
from apps.book_market.models import OrderBook


class OrderDetailView(generics.RetrieveAPIView):
    serializer_class = OrderReadSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'id'

    def get_queryset(self):
        return (OrderBook.objects
                .filter(user=self.request.user)
                .prefetch_related("items__book"))