from rest_framework import generics
from .serializers import OrderCreateSerializer
from rest_framework.permissions import IsAuthenticated


class OrderCreateView(generics.CreateAPIView):
    serializer_class = OrderCreateSerializer
    permission_classes = [IsAuthenticated]


