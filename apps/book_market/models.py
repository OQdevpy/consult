from django.db import models
from django.conf import settings

from ckeditor.fields import RichTextField
from apps.payment.models import Provider
from decimal import Decimal, ROUND_HALF_UP
from django.conf import settings
from django.db.models.functions import Coalesce
from django.db.models import F, Sum


from apps.common.models import BaseModel
from apps.accounts.models import User
from apps.payment.models import Provider





# Create your models here.


class Book(BaseModel):
    name = models.CharField(max_length=100)
    file = models.FileField(upload_to='book_pdf/', blank=True, null=True, verbose_name="File")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    image_url = models.ImageField(upload_to='book_images/', blank=True, null=True, verbose_name="Image")
    description = RichTextField(blank=True, verbose_name="Description")
    year = models.PositiveSmallIntegerField(blank=True, null=True, verbose_name="Year")

    class Meta:
        verbose_name = "Book"
        verbose_name_plural = "Books"

    def __str__(self):
        return self.name


class OrderBook(BaseModel):
    class Status(models.TextChoices):
        DRAFT = "draft", ("Draft")
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        CANCELLED = "cancelled", "Cancelled"

    class OrderType(models.TextChoices):
        ElECTRON = "electron", "Electron"
        PRINT = "print", "Print"
        DISK = "disk", "Disk"

    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="User")
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    order_type = models.CharField(max_length=20, choices=OrderType.choices, default=OrderType.ElECTRON)
    provider = models.CharField(verbose_name="Provider", max_length=255, choices=Provider.choices)


    class Meta:
        verbose_name = "Order"
        verbose_name_plural = "Orders"

    def __str__(self):
        return f"Order #{self.pk} by {self.user}"
    
    def get_payment_url(self):
        payment_url = ""
        return_url = settings.PROVIDERS["return_url"]

        if self.provider == Provider.CLICK:
            url = settings.PROVIDERS["click"]["url"]  # noqa
            merchant_id = settings.PROVIDERS["click"]["merchant_id"]
            service_id = settings.PROVIDERS["click"]["merchant_service_id"]
            params = (
                f"?service_id={service_id}&merchant_id={merchant_id}&"                                  
                f"amount={self.amount}&transaction_param={self.id}&return_url={return_url}"
            )
            payment_url = f'{settings.PROVIDERS["click"]["url"]}/{params}'

        return payment_url

    def recalc_total(self):
        agg = self.items.aggregate(
            total=Coalesce(Sum(F('price_snapshot') * F('quantity')), Decimal('0.00'))
        )
        total = (agg['total'] or Decimal('0.00')).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        self.total_amount = total
        return total
    def build_payment_url(self, provider: str) -> str:
        amount = Decimal(self.total_amount).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        return_url = settings.PROVIDERS["return_url"]

        if provider == Provider.CLICK:
            cfg = settings.PROVIDERS["click"]
            params = (
                f"?service_id={cfg['merchant_service_id']}"
                f"&merchant_id={cfg['merchant_id']}"
                f"&amount={amount}"
                f"&transaction_param={self.id}"
                f"&return_url={return_url}"
            )
            return f"{cfg['url']}/{params}"

        raise ValueError("Unsupported provider")


class OrderItem(BaseModel):
    order = models.ForeignKey(OrderBook, on_delete=models.CASCADE, related_name="items", verbose_name="Order")
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="order_items", verbose_name="Book")
    quantity = models.PositiveIntegerField(default=1)
    price_snapshot = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "Order Item"
        verbose_name_plural = "Order Items"
        constraints = [
            models.UniqueConstraint(fields=["order", "book"], name="uniq_order_book")
        ]
        indexes = [
            models.Index(fields=["order"]),
            models.Index(fields=["book"])
        ]

    def __str__(self):

        book_name = getattr(self.book, "name", None) or "No Book"
        return f"{book_name} × {self.quantity} (#{self.pk})"

    @property
    def subtotal(self):
        return (self.price_snapshot or Decimal('0.00')) * Decimal(self.quantity or 0)