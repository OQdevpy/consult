from django.urls import path

from .views import GoogleSocialAuthView, FacebookSocialAuthView, GoogleCallBackView, AppleSocialAuthView, AppleCallBackView, FacebookCallBackView

urlpatterns = [
    path('google/', GoogleSocialAuthView.as_view()),
    path('facebook/', FacebookSocialAuthView.as_view()),
    path('apple/', AppleSocialAuthView.as_view()),
    path('google_callback', GoogleCallBackView.as_view()),
    path('facebook_callback', FacebookCallBackView.as_view()),
    path('apple_callback', AppleCallBackView.as_view()),
]
