from django.contrib import admin
from django import forms
from django.db import models
from .models import (
    SiteSettings, HeroSection, Service, Feature,
    Statistic, FAQ, Testimonial, Route, Car, BookingRequest,
    HeroSlider, LandscapeImage
)

admin.site.site_header = "Transfer Vienna Admin"
admin.site.site_title = "Transfer Vienna"
admin.site.index_title = "Управление сайтом"
admin.site.site_url = "/"

try:
    from ckeditor.widgets import CKEditorWidget
except Exception:
    CKEditorWidget = None


class BaseModelAdmin(admin.ModelAdmin):
    list_per_page = 25
    save_on_top = True
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(SiteSettings)
class SiteSettingsAdmin(BaseModelAdmin):
    fieldsets = (
        (None, {
            'fields': ('logo', 'phone', 'phone_2', 'email', 'whatsapp', 'telegram', 'address', 'working_hours')
        }),
        ('Соцсети', {
            'fields': ('facebook', 'instagram',)
        }),
        ('SEO', {
            'fields': ('seo_text_ru', 'seo_text_en')
        }),
    )

    readonly_fields = ()

    def has_add_permission(self, request):
        return False if self.model.objects.count() > 0 else super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False

    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


# `HeroSection` is registered here so the main hero block is editable in admin.
# Use `HeroSlider` for optional multi-slide hero banners.
@admin.register(HeroSection)
class HeroSectionAdmin(BaseModelAdmin):
    list_display = ['badge', 'title_ru', 'is_active']
    list_editable = ['is_active']
    search_fields = ['badge', 'title_ru', 'title_en']
    fields = (
        'badge',
        ('title_ru', 'title_en'),
        ('subtitle_ru', 'subtitle_en'),
        ('button_text_ru', 'button_text_en'),
        ('secondary_button_text_ru', 'secondary_button_text_en'),
        'image',
        'is_active',
    )

    def has_add_permission(self, request):
        return False if self.model.objects.count() > 0 else super().has_add_permission(request)

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroSlider)
class HeroSliderAdmin(BaseModelAdmin):
    ordering = ['order']
    list_display = ['title_ru', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']
    fields = (
        ('title_ru', 'title_en'),
        ('subtitle_ru', 'subtitle_en'),
        'image',
        ('button_text_ru', 'button_text_en'),
        'button_link',
        'order',
        'is_active',
    )
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(Service)
class ServiceAdmin(BaseModelAdmin):
    list_display = ['title_ru', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']


@admin.register(Feature)
class FeatureAdmin(BaseModelAdmin):
    list_display = ['title_ru', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(Statistic)
class StatisticAdmin(BaseModelAdmin):
    list_display = ['value', 'label_ru', 'order']
    list_editable = ['order']


@admin.register(FAQ)
class FAQAdmin(BaseModelAdmin):
    list_display = ['question_ru', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(Testimonial)
class TestimonialAdmin(BaseModelAdmin):
    list_display = ['name', 'rating', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(Route)
class RouteAdmin(BaseModelAdmin):
    list_display = ['title_ru', 'price', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']


@admin.register(LandscapeImage)
class LandscapeImageAdmin(BaseModelAdmin):
    list_display = ['title_ru', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']
    fields = (
        ('title_ru', 'title_en'),
        ('caption_ru', 'caption_en'),
        'image',
        'order',
        'is_active',
    )


@admin.register(Car)
class CarAdmin(BaseModelAdmin):
    list_display = ['title_ru', 'baggage', 'passengers', 'air_conditioning', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']
    fields = ['title_ru', 'title_en', 'description_ru', 'description_en', 'photo', 'embed_url', 'baggage', 'passengers', 'air_conditioning', 'order', 'is_active']


@admin.register(BookingRequest)
class BookingRequestAdmin(BaseModelAdmin):
    list_display = ['name', 'phone', 'email', 'route', 'created_at']
    readonly_fields = ['created_at']
    search_fields = ['name', 'phone', 'email', 'route']
    date_hierarchy = 'created_at'
