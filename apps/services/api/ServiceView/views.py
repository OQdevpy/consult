from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveAPIView, RetrieveUpdateAPIView, \
    RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly
from apps.services.models import ServiceCategory, ServiceItem, ServicePackage, PackageService, PackageFeature
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from apps.services.models import Service
from .serializers import (
    ServiceCategorySerializer, ServiceSerializer,
    ServiceItemSerializer, ServicePackageSerializer,
    PackageServiceSerializer, PackageFeatureSerializer
)


class ServiceCategoryAPIView(ListAPIView):
    serializer_class = ServiceCategorySerializer
    permission_classes = [IsAuthenticated]
    queryset = ServiceCategory.objects.filter(is_active=True)


class ServiceListCreateAPIView(ListCreateAPIView):
    serializer_class = ServiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Service.objects.all()
    filter_backends = (SearchFilter, OrderingFilter, DjangoFilterBackend)
    filterset_fields = ["is_free", "is_active", "is_popular", "duration", 'category__name']
    search_fields = ["name", "description"]
    ordering_fields = ["price", "orders", "name"]
    ordering = ["orders"]

    def get_queryset(self):
        qs = super().get_queryset()
        if not (self.request.user and self.request.user.is_staff):
            qs = qs.filter(is_active=True)
        return qs


class ServiceDetailAPIView(ListAPIView):
    serializer_class = ServiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Service.objects.all()


class ServiceItemAPIView(ListAPIView):
    serializer_class = ServiceItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = ServiceItem.objects.all()


class ServicePackageAPIView(ListAPIView):
    serializer_class = PackageServiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = ServicePackage.objects.all()


class PackageServiceAPIView(ListAPIView):
    serializer_class = PackageServiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = PackageService.objects.all()


class PackageFeatureAPIView(ListAPIView):
    serializer_class = PackageFeatureSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = PackageFeature.objects.all()
