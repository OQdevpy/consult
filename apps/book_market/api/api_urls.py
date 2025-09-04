from django.urls import path
from apps.book_market.api.BookView.views import (
        BookListAPIView, BookDetailAPIView, BookYearsAPIView,
    )
from apps.book_market.api.OrderView.views import (
    OrderDetailView
)
from apps.book_market.api.OrderCreateView.views import (
    OrderCreateAPIView, OrderPaymentLinkAPIView
)

app_name = "book_market"


urlpatterns = [
    path('books-list/', BookListAPIView.as_view(), name='books'),
    path('book/<int:id>/', BookDetailAPIView.as_view(), name='book-detail'),
    path('order/<int:id>/', OrderDetailView.as_view(), name='order-detail'),
    path('order/create/', OrderCreateAPIView.as_view(), name='order-create'),
    path('years/', BookYearsAPIView.as_view(), name='book-years'),
    path("orders/payment-link/", OrderPaymentLinkAPIView.as_view(), name="order-payment-link"),

    # path("orders/<int:pk>/", OrderItemUpdateAPIView.as_view(), name="order-update"),

]