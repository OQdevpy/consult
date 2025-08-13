from django.urls import path
from apps.contracts.api.ContractView.views import ContractList


app_name = 'contracts'

urlpatterns = [
    path('', ContractList.as_view(), name='contracts-list'),
]