from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache

from . import models


def clear_home_cache():
    cache.delete('home_page_ru')
    cache.delete('home_page_en')


def clear_site_settings_cache():
    cache.delete('site_settings')
    clear_home_cache()


# Clear caches for models that affect the home page
HOME_MODELS = (
    models.HeroSlider,
    models.Service,
    models.Feature,
    models.Statistic,
    models.FAQ,
    models.Testimonial,
    models.Route,
    models.Car,
    models.HeroSection,
)


for model in HOME_MODELS:
    post_save.connect(lambda sender, **kwargs: clear_home_cache(), sender=model)
    post_delete.connect(lambda sender, **kwargs: clear_home_cache(), sender=model)


# Site settings should clear the site settings cache (and home)
post_save.connect(lambda sender, **kwargs: clear_site_settings_cache(), sender=models.SiteSettings)
post_delete.connect(lambda sender, **kwargs: clear_site_settings_cache(), sender=models.SiteSettings)
