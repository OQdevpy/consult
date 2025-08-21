from django.contrib import admin
from .models import (
    ServiceCategory, Service, ServiceItem,
    ServicePackage, PackageService, PackageFeature,
    ActivityPlans, ServiceRequests
)

class ServiceItemInline(admin.TabularInline):
    model = ServiceItem
    extra = 1

class PackageServiceInline(admin.TabularInline):
    model = PackageService
    extra = 1

class PackageFeatureInline(admin.TabularInline):
    model = PackageFeature
    extra = 1

@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name_uz', 'is_active')
    search_fields = ('name_uz',)
    list_filter = ('is_active',)
    ordering = ('name_uz',)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name_uz', 'category', 'price', 'duration', 'is_active', 'is_popular')
    search_fields = ('name_uz', 'description_uz')
    list_filter = ('category', 'is_active', 'is_popular', 'duration')
    inlines = [ServiceItemInline]
    ordering = ('name_uz',)

@admin.register(ServicePackage)
class ServicePackageAdmin(admin.ModelAdmin):
    list_display = ('name_uz', 'price', 'duration_days', 'is_active')
    search_fields = ('name_uz', 'description_uz')
    list_filter = ('is_active',)
    inlines = [PackageServiceInline, PackageFeatureInline]
    ordering = ('name_uz',)

@admin.register(PackageService)
class PackageServiceAdmin(admin.ModelAdmin):
    list_display = ('package', 'service', 'discount_percent')
    search_fields = ('package__name', 'service__name')
    list_filter = ('package', 'service')

@admin.register(PackageFeature)
class PackageFeatureAdmin(admin.ModelAdmin):
    list_display = ('package', 'feature_name', 'is_included')
    search_fields = ('package__name', 'feature_name')
    list_filter = ('is_included',)


@admin.register(ActivityPlans)
class ActivityPlansAdmin(admin.ModelAdmin):
    list_display = ('region', 'district', 'year', 'month', 'service', 'plan_count', 'created_by_user')
    search_fields = ('region__name', 'district__name', 'service__name')
    list_filter = ('year', 'month', 'service')


@admin.register(ServiceRequests)
class ServiceRequestsAdmin(admin.ModelAdmin):
    list_display = ('contract', 'service', 'status', 'requested_date', 'deadline_date', 'completed_date', 'assigned_to_user')
    search_fields = ('contract__contract_number', 'service__name', 'assigned_to_user__username')
    list_filter = ('status', 'service', 'assigned_to_user')
