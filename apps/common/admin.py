from django.contrib import admin
from django.http import HttpResponseRedirect
from .models import Region, District, SiteSettings, QuestionAnswer
from parler.admin import TranslatableAdmin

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
class QuestionAnswerAdmin(TranslatableAdmin):
    list_display = ('id', 'question_text_any')
    search_fields = ('translations__question_text', 'translations__answer_text')

    def question_text_any(self, obj):
        return obj.safe_translation_getter('question_text', any_language=True)