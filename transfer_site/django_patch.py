"""
Monkey patch for Django 4.2 with Python 3.14 compatibility.
Fixes: 'super' object has no attribute 'dicts' and no __dict__ for setting new attributes
"""

from copy import copy


def patched_basecontext_copy(self):
    """Fixed __copy__ that works with Python 3.14."""
    # Create a basic object and manually set attributes
    duplicate = object.__new__(type(self))
    duplicate._reset_dicts()
    duplicate.dicts = self.dicts[:]
    return duplicate


def patched_context_copy(self):
    """Fixed __copy__ for Context that works with Python 3.14."""
    duplicate = patched_basecontext_copy(self)
    duplicate.autoescape = self.autoescape
    duplicate.use_l10n = self.use_l10n
    duplicate.use_tz = self.use_tz
    duplicate.template_name = self.template_name
    duplicate.render_context = copy(self.render_context)
    duplicate.template = self.template
    return duplicate


def apply_django_patches():
    """Apply patches to Django's template context module."""
    import django.template.context
    
    # Patch BaseContext.__copy__
    django.template.context.BaseContext.__copy__ = patched_basecontext_copy
    
    # Patch Context.__copy__
    django.template.context.Context.__copy__ = patched_context_copy


# Apply patches automatically when this module is imported
apply_django_patches()