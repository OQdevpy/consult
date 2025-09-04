from rest_framework import serializers
from apps.services.models import (
    Service, ServiceCategory, ServiceItem,
    ServicePackage, PackageService, PackageFeature
)


class ServiceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCategory
        fields = [
            "id",
            "name_uz", "name_ru", "name_cry",
        ]


class ServiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceItem
        fields = [
            "id", "service",
            "name_uz", "name_ru", "name_cry",
            "is_active"
        ]

class ServiceSerializer(serializers.ModelSerializer):
    # category = ServiceCategorySerializer()
    items = ServiceItemSerializer(many=True)

    class Meta:
        model = Service
        fields = [
            "id",
            "orders",
            "items",
            "name_uz", "name_ru", "name_cry",
            "description_uz", "description_ru", "description_cry",
            "duration", "slug", "icon",
            "is_free", "is_active", "is_popular"
        ]



class ServicePackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServicePackage
        fields = [
            "id",
            "name_uz", "name_ru", "name_cry",
            "description_uz", "description_ru", "description_cry",
            "price", "is_active", "duration_days", "file"
        ]


class PackageServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = PackageService
        fields = [
            "id", "package", "service", "discount_percent"
        ]


class PackageFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = PackageFeature
        fields = [
            "id", "package", "feature_name", "is_included"
        ]