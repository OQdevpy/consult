from rest_framework import serializers
from apps.contracts.models import Contract


class ContractSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contract
        fields = [
            'contract_number', 'user', 'service', 'package',
            'status', 'start_date', 'end_date', 'signed_by_client',
            'signed_by_admin', 'client_signature_date', 'admin_signature_date',
            'notes'
        ]