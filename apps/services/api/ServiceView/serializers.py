from rest_framework import serializers
from apps.services.models import Service, ServiceCategory, ServiceItem, ServicePackage, PackageService, PackageFeature


class ServiceCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCategory
        fields = ["id", "name", "description", "icon"]


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ["id", "name", "description", "category", "price", "duration", "is_active", "is_popular"]
        extra_kwargs = {
            "is_active": {"write_only": True},
        }

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price manfiy bo‘lishi mumkin emas.")
        return value


class ServiceItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceItem
        fields = ["id", "service", 'name', 'description', "is_active"]
        extra_kwargs = {
            "is_active": {"write_only": True},
        }


class ServicePackageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServicePackage
        fields = ["id", "name", "description", "price", "is_active", "duration_days"]


class PackageServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = PackageService
        fields = ["id", "package", "service", "discount_percent"]


class PackageFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = PackageFeature
        fields = ['id', 'feature_name', 'is_included']