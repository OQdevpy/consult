from django.urls import path
from apps.services.api.ServiceView.views import (
        ServiceCategoryAPIView, ServiceListCreateAPIView, ServiceDetailAPIView,
        ServiceItemAPIView, ServicePackageAPIView, PackageServiceAPIView, PackageFeatureAPIView
    )

app_name = "services"


urlpatterns = [
    path('category/', ServiceCategoryAPIView.as_view(), name='service-category'),
    path('service/', ServiceListCreateAPIView.as_view(), name='service'),
    path('<int:pk>/', ServiceDetailAPIView.as_view(), name='service-detail'),
    path('item/', ServiceItemAPIView.as_view(), name='service-item'),
    path('package/', ServicePackageAPIView.as_view(), name='service-package'),
    path('package-service/', PackageServiceAPIView.as_view(), name='package'),
    path('package-feature/', PackageFeatureAPIView.as_view(), name='package-feature'),
]