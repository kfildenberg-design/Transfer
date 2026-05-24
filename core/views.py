import logging

from django.shortcuts import render, redirect
from django.conf import settings
from django.http import HttpResponseRedirect, JsonResponse
from django.core.cache import cache
from django.core.mail import send_mail
from .models import (
    HeroSection, HeroSlider, Service, Feature, Statistic, 
    FAQ, Testimonial, Route, Car, SiteSettings, LandscapeImage
)
from .forms import BookingForm

logger = logging.getLogger(__name__)


def get_current_language(request):
    return request.session.get('language', 'ru')


def home(request):
    language = get_current_language(request)
    cache_key = f'home_page_{language}'
    cached_context = cache.get(cache_key)
    if cached_context is not None:
        return render(request, 'core/index.html', cached_context)

    slides = HeroSlider.objects.filter(is_active=True).order_by('order')
    services = Service.objects.filter(is_active=True).order_by('order')
    features = Feature.objects.filter(is_active=True).order_by('order')
    statistics = Statistic.objects.all().order_by('order')[:3]
    faqs = FAQ.objects.filter(is_active=True).order_by('order')
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')
    routes = Route.objects.filter(is_active=True).order_by('order')
    landscape_images = LandscapeImage.objects.filter(is_active=True).order_by('order')
    hero_section = HeroSection.objects.filter(is_active=True).order_by('pk').first()
    car = None
    try:
        car = Car.objects.filter(is_active=True).order_by('order').first()
    except Exception:
        car = None
    site_settings = SiteSettings.get_settings()
    
    context = {
        'slides': slides,
        'hero_section': hero_section,
        'services': services,
        'features': features,
        'statistics': statistics,
        'faqs': faqs,
        'testimonials': testimonials,
        'routes': routes,
        'landscape_images': landscape_images,
        'car': car,
        'language': language,
        'site_settings': site_settings,
    }
    
    cache.set(cache_key, context, 300)
    return render(request, 'core/index.html', context)


def set_language(request, lang):
    if lang in ['ru', 'en']:
        request.session['language'] = lang
        cache.delete('home_page_ru')
        cache.delete('home_page_en')
        response = HttpResponseRedirect(request.META.get('HTTP_REFERER', '/'))
        response.set_cookie('django_language', lang)
        return response
    return redirect('home')


def book_transfer(request):
    if request.method != 'POST':
        return redirect('home')

    form = BookingForm(request.POST)
    if form.is_valid():
        booking = form.save()
        site_settings = SiteSettings.get_settings()
        subject = f"Новая заявка на трансфер: {booking.name}"
        message = (
            f"Имя: {booking.name}\n"
            f"Телефон: {booking.phone}\n"
            f"Email: {booking.email}\n"
            f"Маршрут: {booking.route}\n"
            f"Дата: {booking.date or '—'}\n"
            f"Время: {booking.time or '—'}\n"
            f"Сообщение: {booking.message}\n"
            f"Создано: {booking.created_at}"
        )

        recipients = []
        if site_settings.email:
            recipients.append(site_settings.email)

        admin_emails = [email for _, email in getattr(settings, 'ADMINS', []) if email]
        recipients.extend(admin_emails)
        recipients = list(dict.fromkeys(recipients))

        if not recipients:
            fallback = getattr(settings, 'DEFAULT_FROM_EMAIL', None)
            if fallback:
                recipients = [fallback]

        if recipients:
            try:
                send_mail(
                    subject,
                    message,
                    getattr(settings, 'DEFAULT_FROM_EMAIL', 'webmaster@localhost'),
                    recipients,
                    fail_silently=False,
                )
            except Exception as exc:
                logger.exception('Booking notification email failed: %s', exc)

        return JsonResponse({'success': True})
    return JsonResponse({'success': False, 'errors': form.errors}, status=400)
