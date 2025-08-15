from django.contrib import admin
from .models import Contract, Payment

# Register your models here.
@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('contract_number', 'start_date', 'end_date', 'status')
    search_fields = ('contract_number', )
    list_filter = ('status', 'start_date', 'end_date')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('contract', 'amount', 'payment_date', 'status')
    search_fields = ('contract__contract_number', 'status')
    list_filter = ('status', 'payment_date')
