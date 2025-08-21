from rest_framework.generics import ListAPIView
from apps.accounts.permissions import IsAccountant
from apps.contracts.api.ContractView.serializers import ContractSerializer
from apps.contracts.models import Contract


class ContractList(ListAPIView):
    serializer_class = ContractSerializer
    queryset = Contract.objects.all()
    permission_classes = [IsAccountant]
    
      


   