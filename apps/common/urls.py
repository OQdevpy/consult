from .views import (
    GoodsignPasswordAuthView, GoodsignCompanyLoginView,
    QuestionAnswerAPIView, BranchListAPIView, SiteStatAPIView
)

from django.urls import path

app_name = 'common'

urlpatterns = [
    path('didox/password/', GoodsignPasswordAuthView.as_view(), name='goodsign-password-auth'),
    path('didox/company-login/', GoodsignCompanyLoginView.as_view(), name='goodsign-company-login'),
    path('question-answer/', QuestionAnswerAPIView.as_view(), name='question-answer'),
    path('branches/', BranchListAPIView.as_view(), name='branch-list'),
    path('site-stat/', SiteStatAPIView.as_view(), name='site-stat'),
]