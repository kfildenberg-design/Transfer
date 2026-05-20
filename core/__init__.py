"""Core app initialization."""
# Import signals to ensure cache invalidation hooks are registered when the app loads
try:
	from . import signals  # noqa: F401
except Exception:
	# If signals fail to import (e.g., during migrations), ignore to avoid breaking startup
	pass