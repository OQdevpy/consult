from rest_framework import status, serializers
from rest_framework.response import Response
from rest_framework.generics import CreateAPIView
from rest_framework.decorators import action
from django.db import transaction
from django.utils import timezone
import logging

from apps.accounts.permissions import IsAuthenticated


from .serializers import ContractCreateSerializer, PaymentCreateSerializer, ContractDetailSerializer
from ...models import Contract, Payment

logger = logging.getLogger(__name__)



class ContractCreateView(CreateAPIView):
    """Create new contract through DIDOX"""
    serializer_class = ContractCreateSerializer
    permission_classes = (IsAuthenticated,)

    def create(self, request, *args, **kwargs):
        """Create new contract"""
        try:
            serializer = self.get_serializer(data=request.data, context={'request': request})
            serializer.is_valid(raise_exception=True)
            
            contract = serializer.save()

            response_serializer = ContractDetailSerializer(contract)
            response_data = {
                'success': True,
                'message': "Shartnoma muvaffaqiyatli yaratildi",
                'data': response_serializer.data
            }
            
            return Response(response_data, status=status.HTTP_201_CREATED)
            
        except serializers.ValidationError as e:
            logger.error(f"Validation error in contract creation: {str(e)}")
            return Response({
                'success': False,
                'message': "Ma'lumotlarda xatolik mavjud",
                'errors': e.detail
            }, status=status.HTTP_400_BAD_REQUEST)
            
        except Exception as e:
            logger.error(f"Unexpected error in contract creation: {str(e)}")
            return Response({
                'success': False,
                'message': "Shartnoma yaratishda xatolik yuz berdi",
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class ContractSignView(CreateAPIView):
    """
    Shartnomani imzolash uchun API View
    
    POST /api/contracts/{id}/sign/
    {
        "signature_type": "client",  // yoki "admin"
        "signature_data": "base64_signature_data"
    }
    """
    permission_classes = (IsAuthenticated,)
    
    def post(self, request, contract_id):
        """Shartnomani imzolash"""
        try:
            contract = Contract.objects.get(id=contract_id)
            signature_type = request.data.get('signature_type')
            signature_data = request.data.get('signature_data')
            
            if signature_type not in ['client', 'admin']:
                return Response({
                    'success': False,
                    'message': "Imzo turi noto'g'ri ('client' yoki 'admin' bo'lishi kerak)"
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Contract holatini tekshirish
            if contract.status == 'cancelled':
                return Response({
                    'success': False,
                    'message': "Bekor qilingan shartnomani imzolab bo'lmaydi"
                }, status=status.HTTP_400_BAD_REQUEST)
            
            with transaction.atomic():
                # Imzo qo'yish
                if signature_type == 'client':
                    contract.signed_by_client = True
                    contract.client_signature_date = timezone.now()
                elif signature_type == 'admin':
                    contract.signed_by_admin = True
                    contract.admin_signature_date = timezone.now()
                
                # Agar ikkala tomon ham imzolagan bo'lsa, statusni o'zgartirish
                if contract.signed_by_client and contract.signed_by_admin:
                    contract.status = 'pending'
                
                contract.save()
                
                # DIDOX ga imzo yuborish
                try:
                    if contract.didox_contract_data and 'id' in contract.didox_contract_data:
                        didox_signature_data = {
                            'signature_type': signature_type,
                            'signature_data': signature_data,
                            'signed_at': timezone.now().isoformat()
                        }
                        
                        sign_didox_contract(
                            contract.didox_contract_data['id'], 
                            didox_signature_data
                        )
                        
                except DidoxAPIError as e:
                    logger.error(f"DIDOX signing failed for contract {contract.contract_number}: {str(e)}")
                
                logger.info(f"Contract {contract.contract_number} signed by {signature_type}")
                
                return Response({
                    'success': True,
                    'message': f"Shartnoma {signature_type} tomonidan imzolandi",
                    'data': {
                        'contract_number': contract.contract_number,
                        'status': contract.status,
                        'signed_by_client': contract.signed_by_client,
                        'signed_by_admin': contract.signed_by_admin,
                        'client_signature_date': contract.client_signature_date,
                        'admin_signature_date': contract.admin_signature_date
                    }
                }, status=status.HTTP_200_OK)
                
        except Contract.DoesNotExist:
            return Response({
                'success': False,
                'message': "Shartnoma topilmadi"
            }, status=status.HTTP_404_NOT_FOUND)
            
        except Exception as e:
            logger.error(f"Contract signing failed: {str(e)}")
            return Response({
                'success': False,
                'message': "Imzolashda xatolik yuz berdi",
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)


class PaymentCreateView(CreateAPIView):
    """
    To'lov yaratish uchun API View
    
    POST /api/contracts/payment/
    {
        "contract": 1,
        "amount": 1000000.00,
        "transaction_id": "TXN123456789",
        "payment_details": {"method": "card", "gateway": "payme"}
    }
    """
    serializer_class = PaymentCreateSerializer
    permission_classes = (IsAuthenticated,)
    
    def create(self, request, *args, **kwargs):
        """Yangi to'lov yaratish"""
        try:
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            
            with transaction.atomic():
                payment = serializer.save()
                
                # Contract statusini yangilash
                contract = payment.contract
                if payment.status == 'completed':
                    contract.status = 'completed'
                    contract.save(update_fields=['status'])
                
                logger.info(f"Payment created for contract {contract.contract_number}: {payment.amount}")
                
                return Response({
                    'success': True,
                    'message': "To'lov muvaffaqiyatli yaratildi",
                    'data': PaymentCreateSerializer(payment).data
                }, status=status.HTTP_201_CREATED)
                
        except Exception as e:
            logger.error(f"Payment creation failed: {str(e)}")
            return Response({
                'success': False,
                'message': "To'lov yaratishda xatolik yuz berdi",
                'error': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)
