import requests
from rest_framework.generics import ListAPIView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.accounts.models import User
from apps.common.models import Branch, QuestionAnswer
from apps.common.serializers import BranchSerializer, QuestionAnswerSerializer
from apps.services.models import Service, ServiceRequests
from django.utils.timezone import now


class GoodsignPasswordAuthView(APIView):
	
	def post(self, request):
		tax_id = '50708045210022'
		password = 'QoOm07082004..'
		if not tax_id or not password:
			return Response({
				'success': False,
				'message': "tax_id va password majburiy"
			}, status=status.HTTP_400_BAD_REQUEST)

		url = f"https://stage.goodsign.biz/v1/auth/{tax_id}/password/ru"
		payload = {"password": password}
		try:
			res = requests.post(url, json=payload, timeout=20)
			if res.status_code == 200:
				return Response({
					'success': True,
					'status': res.status_code
				}, status=status.HTTP_200_OK)
			else:
				return Response({
					'success': False,
					'status': res.status_code,
					'message': res.text
				}, status=res.status_code)
		except Exception as e:
			return Response({
				'success': False,
				'message': str(e)
			}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class GoodsignCompanyLoginView(APIView):
	
	def post(self, request):
		company_id = '200523356'
		token = request.data.get('token')
		tax_id = '50708045210022'
		password = 'QoOm07082004..'

		# Avval tokenni tax_id va password orqali olish
		if not token:
			if not tax_id or not password:
				return Response({
					'success': False,
					'message': "token yo'q bo'lsa, tax_id va password majburiy"
				}, status=status.HTTP_400_BAD_REQUEST)

			url_token = f"https://stage.goodsign.biz/v1/auth/{tax_id}/password/ru"
			payload = {"password": password}
			try:
				res_token = requests.post(url_token, json=payload, timeout=20)
				if res_token.status_code == 200:
					data_token = res_token.json()
					token = data_token.get('token')
					if not token:
						return Response({
							'success': False,
							'message': "Token olinmadi"
						}, status=status.HTTP_400_BAD_REQUEST)
				else:
					return Response({
						'success': False,
						'status': res_token.status_code,
						'message': res_token.text
					}, status=res_token.status_code)
			except Exception as e:
				return Response({
					'success': False,
					'message': str(e)
				}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

		# Endi company login
		if not company_id or not token:
			return Response({
				'success': False,
				'message': "company_id va token majburiy"
			}, status=status.HTTP_400_BAD_REQUEST)

		url = f"https://stage.goodsign.biz/v1/auth/company/{company_id}/login/ru"
		headers = {"user-key": token}
		try:
			res = requests.post(url, headers=headers, timeout=20)
			if res.status_code == 200:
				return Response({
					'success': True,
					'status': res.status_code
				}, status=status.HTTP_200_OK)
			else:
				return Response({
					'success': False,
					'status': res.status_code,
					'message': res.text
				}, status=res.status_code)
		except Exception as e:
			return Response({
				'success': False,
				'message': str(e)
			}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class QuestionAnswerAPIView(ListAPIView):
    queryset = QuestionAnswer.objects.all()
    serializer_class = QuestionAnswerSerializer


class BranchListAPIView(ListAPIView):
	queryset = Branch.objects.all()
	serializer_class = BranchSerializer
	pagination_class = None


class SiteStatAPIView(APIView):
    def get(self, request):
        today = now().date()
        year_start = today.replace(month=1, day=1)

        users_count = User.objects.count()
        service_count = Service.objects.count()
        todays_services = ServiceRequests.objects.filter(created_at__date=today).count()
        current_year_services = ServiceRequests.objects.filter(created_at__gte=year_start).count()

        return Response({
            "users_count": users_count,
            "service_count": service_count,
            "todays_services": todays_services,
            "current_year_services": current_year_services,
        })
