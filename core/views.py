from django.shortcuts import render, redirect
from django.conf import settings
from django.http import HttpResponseRedirect, JsonResponse
from django.core.cache import cache
from django.core.mail import send_mail
from .models import (
    HeroSection, HeroSlider, Service, Feature, Statistic, 
    FAQ, Testimonial, Route, Car, SiteSettings
)
from .forms import BookingForm


def get_current_language(request):
    return request.session.get('language', 'ru')


def home(request):
    language = get_current_language(request)
    cache_key = f'home_page_{language}'
    cached_response = cache.get(cache_key)
    if cached_response is not None:
        return cached_response

    slides = HeroSlider.objects.filter(is_active=True).order_by('order')
    services = Service.objects.filter(is_active=True).order_by('order')
    features = Feature.objects.filter(is_active=True).order_by('order')
    statistics = Statistic.objects.all().order_by('order')[:3]
    faqs = FAQ.objects.filter(is_active=True).order_by('order')
    testimonials = Testimonial.objects.filter(is_active=True).order_by('order')
    routes = Route.objects.filter(is_active=True).order_by('order')
    car = None
    try:
        car = Car.objects.filter(is_active=True).order_by('order').first()
    except Exception:
        car = None
    site_settings = SiteSettings.get_settings()
    
    context = {
        'slides': slides,
        'services': services,
        'features': features,
        'statistics': statistics,
        'faqs': faqs,
        'testimonials': testimonials,
        'routes': routes,
        'car': car,
        'language': language,
        'site_settings': site_settings,
    }
    
    response = render(request, 'core/index.html', context)
    cache.set(cache_key, response, 300)
    return response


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
        to_email = site_settings.email or getattr(settings, 'DEFAULT_FROM_EMAIL', None)
        subject = f"Новая заявка на трансфер: {booking.name}"
        message = f"Имя: {booking.name}\nТелефон: {booking.phone}\nEmail: {booking.email}\nМаршрут: {booking.route}\nСообщение: {booking.message}\nСоздано: {booking.created_at}"
        if to_email:
            try:
                send_mail(subject, message, getattr(settings, 'DEFAULT_FROM_EMAIL', to_email), [to_email], fail_silently=True)
            except Exception:
                pass
        return JsonResponse({'success': True})
    else:
        return JsonResponse({'success': False, 'errors': form.errors}, status=400)
