from rest_framework.generics import ListAPIView
from apps.accounts.permissions import IsAccountant
from apps.contracts.api.ContractView.serializers import ContractSerializer
from apps.contracts.models import Contract
from .filters import ContractFilter
from django_filters.rest_framework import DjangoFilterBackend


class ContractList(ListAPIView):
    serializer_class = ContractSerializer
    queryset = Contract.objects.all()
    permission_classes = [IsAccountant]
    filter_backends = [DjangoFilterBackend]
    filterset_class = ContractFilter
      

    
   