import requests, uuid, os, logging
from django.conf import settings
from rest_framework import serializers
from django.utils import timezone
from django.db import transaction
from django.conf import settings

from apps.common.models import SiteSettings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


from ...models import Contract, Payment
from apps.accounts.models import User
from apps.services.models import Service, ServicePackage
from ...utils import  create_didox_client, DidoxAPIError


class ContractCreateSerializer(serializers.Serializer):
    service_package_id = serializers.IntegerField(required=True)
    
    class Meta:
        fields = ['service_package_id']

    def validate_service_package_id(self, value):
        """Validate service package exists and user has access"""
        service_package = ServicePackage.objects.filter(
            id=value
        ).first()
        
        if not service_package:
            raise serializers.ValidationError("Service package not found or access denied.")
        
        if not service_package.file:
            raise serializers.ValidationError("Service package does not have a file attached.")
            
        return value

    def _prepare_didox_payload(self, org, service_package):
        """Prepare payload for DIDOX API with mock data"""
        
        current_date = timezone.now().strftime('%Y-%m-%d')
        document_no = f"DOC-{uuid.uuid4().hex[:8].upper()}"
        contract_no = f"CONTRACT-{uuid.uuid4().hex[:8].upper()}"
        
        return {
            "Document": {
                "DocumentNo": document_no,
                "DocumentDate": current_date,
                "DocumentName": f"Service Contract - {service_package.name if hasattr(service_package, 'name') else 'Package'}"
            },
            "ContractDoc": {
                "ContractNo": contract_no,
                "ContractDate": current_date
            },
            "SellerTin": "200523356",  # Mock seller TIN
            "Seller": {
                "Name": "\"DIDOX TECH\" MCHJ",  # Mock seller name
                "BranchCode": "",
                "BranchName": "",
                "Address": "ГОРОД ТАШКЕНТ ЯШНАБАДСКИЙ РАЙОН Фидойилар МФЙ, Махтумкули кучаси, 114а-уй"
            },
            "BuyerTin": "50708045210022",
            "Buyer": {
                "Name": org.name if hasattr(org, 'name') else "",
                "Address": org.address if hasattr(org, 'address') else "",
                "BranchCode": "",
                "BranchName": ""
            }
        }

    def create(self, validated_data):
        """Create contract after successful DIDOX document creation"""
        service_package_id = validated_data.get('service_package_id')
        user = self.context['request'].user
        org = user.organization

        # Get service package
        service_package = ServicePackage.objects.get(id=service_package_id)
        
        # Prepare file path
        if hasattr(service_package.file, 'path'):
            # For local files
            file_path = service_package.file.path
        else:
            # For media URL (if file is served via URL)
            file_path = os.path.join(settings.MEDIA_ROOT, str(service_package.file))
        print(f"File path: {file_path}")
        # Check if file exists
        if not os.path.exists(file_path):
            raise serializers.ValidationError(f"File not found: {file_path}")

        # Prepare DIDOX payload
        didox_payload = self._prepare_didox_payload(org, service_package)
        
        # Create DIDOX client and send document
        client = create_didox_client(timeout=60)  # Increased timeout for file uploads
        
        # Use the enhanced method that accepts payload
        didox_response = client.create_document_full_process_with_payload(
            buyer_tin=org.tin,
            file_path=file_path,
            document_payload=didox_payload
        )
        
        if not didox_response.success:
            logger.error(f"DIDOX document creation failed: {didox_response.error}")
            raise serializers.ValidationError(f"DIDOX document creation failed: {didox_response.error}")
        
        try:
            with transaction.atomic():
                contract = Contract.objects.create(
                    contract_number=didox_payload['ContractDoc']['ContractNo'],
                    user=user,
                    package=service_package,
                    status='created',  # yoki 'pending'
                    didox_contract_data=didox_response.data,  # didox_response_data o'rniga
                    notes=f"Contract created via DIDOX API - Document: {didox_payload['Document']['DocumentName']}",
                    is_owner=False  # yoki kerakli qiymat
                )
                
                logger.info(f"Contract created successfully: {contract.contract_number}")
                return contract
                
        except Exception as e:
            logger.error(f"Failed to save contract to database: {str(e)}")
            raise serializers.ValidationError(f"Failed to save contract: {str(e)}")


class ContractDetailSerializer(serializers.ModelSerializer):
    contract_url = serializers.SerializerMethodField(read_only=True)

    def get_contract_url(self, obj):
        settings_obj = SiteSettings.load()
        return f"{settings_obj.didox_client_url}/documents/{obj.didox_contract_data.get('_id')}/"

    class Meta:
        model = Contract
        fields = '__all__'




class PaymentCreateSerializer(serializers.ModelSerializer):
    """To'lov yaratish uchun serializer"""
    
    class Meta:
        model = Payment
        fields = ['contract', 'amount', 'transaction_id', 'payment_details']
        
    def validate_contract(self, value):
        """Contract holatini tekshirish"""
        if value.status == 'cancelled':
            raise serializers.ValidationError("Bekor qilingan shartnoma uchun to'lov qilish mumkin emas")
        return value
        
    def validate_amount(self, value):
        """To'lov miqdorini tekshirish"""
        if value <= 0:
            raise serializers.ValidationError("To'lov miqdori 0 dan katta bo'lishi kerak")
        return value