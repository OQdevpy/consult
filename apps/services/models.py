from django.db import models

from apps.common.models import BaseModel

# Create your models here.
class ServiceCategory(BaseModel):
    name = models.CharField(max_length=255, verbose_name="Category Name")
    description = models.TextField(blank=True, verbose_name="Description")
    icon = models.ImageField(upload_to='service_categories/', blank=True, null=True, verbose_name="Icon")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    class Meta:
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"

    def __str__(self):
        return self.name
    

class Service(BaseModel):
    DURATION_CHOICES = (
        ("now", "Hoziroq"),
        ("to_1_day", "1 kun ichida"),
        ("to_1_2_day", "1-2 kun ichida"),
        ("to_week", "1 hafta ichida"),
    )
    name = models.CharField(max_length=255, verbose_name="Service Name")
    description = models.TextField(blank=True, verbose_name="Description")
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='services', verbose_name="Category")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    duration = models.CharField(max_length=100, verbose_name="Duration", choices=DURATION_CHOICES, default="now")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    is_popular = models.BooleanField(default=False, verbose_name="Is Popular")


    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return self.name
    

class ServiceItem(BaseModel):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='items', verbose_name="Service")
    name = models.CharField(max_length=255, verbose_name="Item Name")
    description = models.TextField(blank=True, verbose_name="Description")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")

    class Meta:
        verbose_name = "Service Item"
        verbose_name_plural = "Service Items"

    def __str__(self):
        return self.name
    

class ServicePackage(BaseModel):
    name = models.CharField(max_length=255, verbose_name="Package Name")
    description = models.TextField(blank=True, verbose_name="Description")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    duration_days = models.IntegerField(default=365, verbose_name="Validity (days)")
    
    class Meta:
        verbose_name = "Service Package"
        verbose_name_plural = "Service Packages"

    def __str__(self):
            return self.name


class PackageService(models.Model):
    package = models.ForeignKey(ServicePackage, on_delete=models.CASCADE, related_name='package_services', verbose_name="Package")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='package_services', verbose_name="Service")
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name="Discount (%)")

    class Meta:
        unique_together = ('package', 'service')
        verbose_name = "Package Service"
        verbose_name_plural = "Package Services"

    def __str__(self):
        return f"{self.package.name} - {self.service.name}"


class PackageFeature(BaseModel):
    package = models.ForeignKey(ServicePackage, on_delete=models.CASCADE, related_name='features', verbose_name="Package")
    feature_name = models.CharField(max_length=255, verbose_name="Feature Name")
    is_included = models.BooleanField(default=True, verbose_name="Is Included")

    class Meta:
        verbose_name = "Package Feature"
        verbose_name_plural = "Package Features"

    def __str__(self):
        return f"{self.package.name}: {self.feature_name}"