from rest_framework.response import Response
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveAPIView, RetrieveUpdateAPIView, \
    RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.views import APIView
from .filters import BookFilter
from django_filters.rest_framework import DjangoFilterBackend

from .serializers import BookListSerializer, BookDetailSerializer

from apps.book_market.models import Book


class BookListAPIView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookListSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = BookFilter



class BookDetailAPIView(RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookDetailSerializer
    permission_classes = (IsAuthenticated, )
    lookup_field = 'id'


class BookYearsAPIView(APIView):
    def get(self, request):
        years = (
            Book.objects
            .values_list('year', flat=True)
            .distinct()
            .order_by('year')   # o'sish tartibida
        )
        return Response(list(years))  # JSON: [1998, 2001, 2005, ...]