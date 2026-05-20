"""
Context processors for site settings.
"""

from django.core.cache import cache


def site_settings(request):
    """Add site settings to all templates."""
    from .models import SiteSettings

    settings = cache.get('site_settings')
    if settings is None:
        try:
            settings = SiteSettings.objects.first()
            if not settings:
                settings, _ = SiteSettings.objects.get_or_create(pk=1)
            cache.set('site_settings', settings, 300)
        except Exception:
            settings = None

    return {'site_settings': settings}
