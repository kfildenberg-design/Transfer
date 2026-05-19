"""
Context processors for site settings.
"""

def site_settings(request):
    """Add site settings to all templates."""
    from .models import SiteSettings
    try:
        settings = SiteSettings.objects.first()
        if not settings:
            settings, _ = SiteSettings.objects.get_or_create(pk=1)
    except Exception:
        settings = None
    
    return {'site_settings': settings}
