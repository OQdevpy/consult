from django.contrib import admin
from django.http import HttpResponseRedirect
from .models import Branch, Region, District, SiteSettings, QuestionAnswer


# Register your models here.

@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ('name', 'code')
    search_fields = ('name', 'code')

@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'code')
    search_fields = ('name', 'code')
    list_filter = ('region',)

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'contact_email', 'didox_url')
    search_fields = ('site_name', 'contact_email')
    
    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False
    
    def changelist_view(self, request, extra_context=None):
        # Agar object mavjud bo'lmasa, yaratish
        if not SiteSettings.objects.exists():
            SiteSettings.objects.create()
        
        # Avtomatik ravishda edit sahifasiga yo'naltirish
        obj = SiteSettings.objects.first()
        return HttpResponseRedirect(f'/admin/common/sitesettings/{obj.pk}/change/')


@admin.register(QuestionAnswer)
class QuestionAnswerAdmin(admin.ModelAdmin):
    list_display = ('id', 'question_uz')
    search_fields = ('question_uz', 'question_ru', 'question_cry', 'answer_uz', 'answer_ru', 'answer_cry')

    
@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'inn', 'address')
    search_fields = ('name', 'inn', 'address')
    list_filter = ('region',)