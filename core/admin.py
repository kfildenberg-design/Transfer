from django.contrib import admin
from django import forms
from django.db import models
from .models import (
    SiteSettings, HeroSection, Service, Feature,
    Statistic, FAQ, Testimonial, Route, Car, BookingRequest, HeroSlider
)

admin.site.site_header = "Transfer Vienna Admin"
admin.site.site_title = "Transfer Vienna"
admin.site.index_title = "Управление сайтом"
admin.site.site_url = "/"

try:
    from ckeditor.widgets import CKEditorWidget
except Exception:
    CKEditorWidget = None


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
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


# `HeroSection` is intentionally not registered here to avoid duplicate
# hero configuration in admin. Use `HeroSlider` (multiple slides) instead.


@admin.register(HeroSlider)
class HeroSliderAdmin(admin.ModelAdmin):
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
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['title_ru', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ['title_ru', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ['value', 'label_ru', 'order']
    list_editable = ['order']


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question_ru', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'rating', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ['title_ru', 'price', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['title_ru', 'baggage', 'passengers', 'air_conditioning', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title_ru', 'title_en']
    formfield_overrides = {}
    if CKEditorWidget:
        formfield_overrides = {models.TextField: {'widget': CKEditorWidget}}


@admin.register(BookingRequest)
class BookingRequestAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'route', 'created_at']
    readonly_fields = ['created_at']
    search_fields = ['name', 'phone', 'email', 'route']
