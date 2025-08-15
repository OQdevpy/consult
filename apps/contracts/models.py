import uuid

from django.db import models
from apps.accounts.models import User
from apps.common.models import BaseModel
from apps.services.models import Service, ServicePackage

# Create your models here.


class Contract(BaseModel):
    STATUS_CHOICES = (
        ("created", "Created"),
        ("pending", "Pending"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    )
    contract_number = models.CharField(max_length=10, unique=True, null=False, blank=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    package = models.ForeignKey(ServicePackage, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="created")
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField(auto_now=True)
    signed_by_client = models.BooleanField(default=False)
    signed_by_admin = models.BooleanField(default=False)
    client_signature_date = models.DateTimeField(null=True, blank=True)
    admin_signature_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(null=True, blank=True)
    is_owner = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Contract'
        verbose_name_plural = 'Contracts'


class Payment(BaseModel):
    STATUS_CHOICES = (
        ("created", "Created"),
        ("pending", "Pending"),
        ("completed", "Completed"),
        ("failed", "Failed"),
        ("refunded", "Refunded"),
    )
    contract = models.ForeignKey(Contract, on_delete=models.CASCADE)
    amount = models.DecimalField(decimal_places=2, max_digits=10)
    payment_date = models.DateTimeField(auto_now_add=True)
    transaction_id = models.CharField(max_length=100, null=False, blank=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="created")
    payment_details = models.JSONField(null=True, blank=True)