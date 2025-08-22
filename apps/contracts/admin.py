from django.contrib import admin
from .models import Contract

# Register your models here.
@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ('contract_number', 'start_date', 'end_date', 'status')
    search_fields = ('contract_number', )
    list_filter = ('status', 'start_date', 'end_date')
