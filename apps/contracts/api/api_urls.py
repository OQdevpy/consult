from django.urls import path
from apps.contracts.api.ContractView.views import ContractList
from apps.contracts.api.ContractCreate.views import (
    ContractCreateView, 
    ContractSignView, 
    PaymentCreateView
)


app_name = 'contracts'

urlpatterns = [
    # Contract ro'yxati
    path('', ContractList.as_view(), name='contracts-list'),
    
    # Contract yaratish
    path('create/', ContractCreateView.as_view(), name='contract-create'),
    
    # Contract imzolash
    path('<int:contract_id>/sign/', ContractSignView.as_view(), name='contract-sign'),
    
    # To'lov yaratish
    path('payment/', PaymentCreateView.as_view(), name='payment-create'),
]