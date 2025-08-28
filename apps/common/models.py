from django.db import models
from django.utils.translation import gettext_lazy as _, gettext
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.core.validators import RegexValidator

from ckeditor.fields import RichTextField



class SingletonModel(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
        self.__class__.objects.filter(pk__gt=1).delete()

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj
    
    def delete(self, *args, **kwargs):
        pass


class SiteSettings(SingletonModel):
    site_name = models.CharField(max_length=200, default="Mening Saytim")
    logo = models.ImageField(upload_to="logos/", blank=True, null=True)
    contact_email = models.EmailField(default="admin@example.com")
    didox_user_token = models.CharField(max_length=255, blank=True, null=True)
    didox_partner_token = models.CharField(max_length=255, blank=True, null=True)
    didox_url = models.URLField(default="https://api.didox.uz/v1/contract")
    didox_seller_address = models.CharField(max_length=255, blank=True, null=True)
    didox_client_url = models.URLField(default="https://web.goodsign.uz")
    tax_spic = models.CharField(
        verbose_name=_("Soliq SPIC"),
        default="",
        max_length=20
    )
    tax_service_code = models.CharField(
        verbose_name=_("Soliq service code"),
        max_length=100,
        blank=True,
        null=True
    )
    tax_package_code = models.CharField(
        verbose_name=_("Soliq package_code"),
        max_length=255,
        default=""
    )
    tax_nds = models.IntegerField(
        default=15,
        verbose_name=_("Soliq NDS")
    )
    tax_tin = models.CharField(
        verbose_name="Soliq INN",
        default="",
        max_length=9
    )

    def __str__(self):
        return "Sayt sozlamalari"
    

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True

    def delete(self, *args, **kwargs):
        self.is_active = False
        self.save()

    def hard_delete(self, *args, **kwargs):
        super().delete(*args, **kwargs)


class Region(BaseModel):
    name = models.CharField(max_length=100, unique=True, verbose_name=_("Viloyatning nomi"))
    code = models.CharField(max_length=10, unique=True, verbose_name=_("Viloyatning kodi"))

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("Viloyat")
        verbose_name_plural = _("Viloyatlar")
        ordering = ['name']
        db_table = 'region'


class District(BaseModel):
    name = models.CharField(max_length=100, verbose_name=_("Tumanning nomi"))
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='districts', verbose_name=_("Viloyat"))
    code = models.CharField(max_length=10, verbose_name=_("Tumanning kodi"))


    def __str__(self):
        return f"{self.code}"

    class Meta:
        verbose_name = "Tuman"
        verbose_name_plural = "Tumanlar"
        ordering = ['name']
        unique_together = ('code', 'region')
        db_table = 'district'


class File(BaseModel):
    filename = models.CharField(max_length=255)
    original_filename = models.CharField(max_length=255)
    file_path = models.CharField(max_length=1024)  # yoki FileField ishlatish mumkin
    file_size = models.IntegerField()
    mime_type = models.CharField(max_length=100)

    # Generic Foreign Key uchun kerak bo'lgan 2 ta field
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')  # Bu entity_type + entity_id vazifasini bajaradi

    uploaded_by_user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_filename
    

class QuestionAnswer(BaseModel):
    question_uz = models.CharField(max_length=255, verbose_name=_("Savol (uz)"))
    question_ru = models.CharField(max_length=255, verbose_name=_("Savol (ru)"))
    question_cry = models.CharField(max_length=255, verbose_name=_("Savol (cry)"))
    answer_uz = RichTextField(verbose_name=_("Javob (uz)"))
    answer_ru = RichTextField(verbose_name=_("Javob (ru)"))
    answer_cry = RichTextField(verbose_name=_("Javob (cry)"))

    def __str__(self):
        return self.question_uz or 'QA'


class Branch(models.Model):
    name = models.CharField(max_length=255)
    region = models.OneToOneField(Region, on_delete=models.SET_NULL, null=True, blank=True)
    inn = models.CharField(max_length=9, unique=True, validators=[
        RegexValidator(
            regex=r'^\d{9}$',
            message=_("INN must be 9 digits."),
            code='invalid_inn'
        )
    ])
    address = models.CharField(max_length=255)


    def __str__(self):
        return self.name