from django.db import models

from apps.accounts.models import User
from apps.common.models import BaseModel, Region, District

from ckeditor.fields import RichTextField

# Create your models here.
class ServiceCategory(BaseModel):
    name_uz = models.CharField(max_length=255, verbose_name="Category Name (Uzbek)")
    name_ru = models.CharField(max_length=255, verbose_name="Category Name (Russian)")
    name_cry = models.CharField(max_length=255, verbose_name="Category Name (Cyrillic)")
    
    class Meta:
        verbose_name = "Service Category"
        verbose_name_plural = "Service Categories"

    def __str__(self):
        return self.name_uz


class Service(BaseModel):
    DURATION_CHOICES = (
        ("now", "Hoziroq"),
        ("to_1_day", "1 kun ichida"),
        ("to_1_2_day", "1-2 kun ichida"),
        ("to_week", "1 hafta ichida"),
    )
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='services', verbose_name="Category", null=True, blank=True)
    orders = models.IntegerField(default=0, verbose_name="Order")
    name_uz = models.CharField(max_length=255, verbose_name="Service Name (Uzbek)")
    name_ru = models.CharField(max_length=255, verbose_name="Service Name (Russian)")
    name_cry = models.CharField(max_length=255, verbose_name="Service Name (Cyrillic)")
    description_uz = RichTextField(blank=True, verbose_name="Description (Uzbek)")
    description_ru = RichTextField(blank=True, verbose_name="Description (Russian)")
    description_cry = RichTextField(blank=True, verbose_name="Description (Cyrillic)")
    is_free = models.BooleanField(default=False, verbose_name="Free")
    icon = models.CharField(max_length=255, blank=True, null=True, verbose_name="Icon")
    duration = models.CharField(max_length=100, verbose_name="Duration", choices=DURATION_CHOICES, default="now")
    slug = models.CharField(max_length=255, verbose_name="Link (Slug)", null=True, blank=True)
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    is_popular = models.BooleanField(default=False, verbose_name="Is Popular")


    class Meta:
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return self.name_uz

class ServiceItem(BaseModel):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='items', verbose_name="Service")
    name_uz = models.CharField(max_length=255, verbose_name="Item Name (Uzbek)")
    name_ru = models.CharField(max_length=255, verbose_name="Item Name (Russian)")
    name_cry = models.CharField(max_length=255, verbose_name="Item Name (Cyrillic)")

    class Meta:
        verbose_name = "Service Item"
        verbose_name_plural = "Service Items"

    def __str__(self):
        return self.name_uz
    

class ServicePackage(BaseModel):
    name_uz = models.CharField(max_length=255, verbose_name="Package Name (Uzbek)")
    name_ru = models.CharField(max_length=255, verbose_name="Package Name (Russian)")
    name_cry = models.CharField(max_length=255, verbose_name="Package Name (Cyrillic)")
    description_uz = RichTextField(blank=True, verbose_name="Description (Uzbek)")
    description_ru = RichTextField(blank=True, verbose_name="Description (Russian)")
    description_cry = RichTextField(blank=True, verbose_name="Description (Cyrillic)")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Price")
    is_active = models.BooleanField(default=True, verbose_name="Is Active")
    duration_days = models.IntegerField(default=365, verbose_name="Validity (days)")
    file = models.FileField(upload_to='service_packages/', blank=True, null=True, verbose_name="File")

    class Meta:
        verbose_name = "Service Package"
        verbose_name_plural = "Service Packages"

    def __str__(self):
            return self.name_uz


class PackageService(models.Model):
    package = models.ForeignKey(ServicePackage, on_delete=models.CASCADE, related_name='package_services', verbose_name="Package")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='package_services', verbose_name="Service")
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0, verbose_name="Discount (%)")

    class Meta:
        unique_together = ('package', 'service')
        verbose_name = "Package Service"
        verbose_name_plural = "Package Services"

    def __str__(self):
        return f"{self.package.name_uz} - {self.service.name_uz}"


class PackageFeature(BaseModel):
    package = models.ForeignKey(ServicePackage, on_delete=models.CASCADE, related_name='features', verbose_name="Package")
    feature_name = models.CharField(max_length=255, verbose_name="Feature Name")
    is_included = models.BooleanField(default=True, verbose_name="Is Included")

    class Meta:
        verbose_name = "Package Feature"
        verbose_name_plural = "Package Features"

    def __str__(self):
        return f"{self.package.name_uz}: {self.feature_name}"


class ServiceRequests(BaseModel):
    STATUS_CHOICES = (
        ("created", "Created"),
        ("pending", "Pending"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    )
    contract = models.ForeignKey('contracts.Contract', on_delete=models.CASCADE, related_name='contracts', verbose_name="Contract")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='service_requests', verbose_name="Service")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="created", verbose_name="Status")
    requested_date = models.DateField(auto_now_add=True, verbose_name="Requested Date")
    deadline_date = models.DateField(null=True, blank=True, verbose_name="Deadline Date")
    completed_date = models.DateField(null=True, blank=True, verbose_name="Completed Date")
    assigned_to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='assigned_user', verbose_name="Assigned To")
    notes = models.TextField(blank=True, verbose_name="Notes")

    class Meta:
        verbose_name = "Service Requests"
        verbose_name_plural = "Service Requests"


class ServiceDeliverables(BaseModel):
    service_request = models.ForeignKey(ServiceRequests, on_delete=models.CASCADE, related_name='service_deliverables_requests', verbose_name="Service Request")
    file_path = models.CharField(max_length=255, null=True, blank=True, verbose_name="File Path")
    content_type = models.CharField(max_length=255, null=True, blank=True, verbose_name="Content Type")
    description = models.CharField(max_length=255, null=True, blank=True, verbose_name="Description")
    created_by_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='service_deliverables_users', verbose_name="Created By")

    class Meta:
        verbose_name = "Service Deliverables"
        verbose_name_plural = "Service Deliverables"


class ActivityPlans(BaseModel):
    region = models.ForeignKey(Region, max_length=255, null=True, blank=True, verbose_name="Region", on_delete=models.CASCADE, related_name='activity_plans')
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='activity_plans_districts', verbose_name="District")
    year = models.IntegerField(verbose_name="Year")
    month = models.IntegerField(verbose_name="Month")
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='activity_plans_services', verbose_name="Service")
    plan_count = models.IntegerField(default=0, verbose_name="Plan Count")
    created_by_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='activity_plans_users', verbose_name="Created By")

    class Meta:
        verbose_name = "Activity Plan"
        verbose_name_plural = "Activity Plans"

