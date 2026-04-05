"""
XP Tracking app configuration for FriendQuest XP project.
"""
from django.apps import AppConfig


class XpTrackingConfig(AppConfig):
    """Configuration for the XP tracking application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.xp_tracking"
    verbose_name = "XP Tracking"

    def ready(self):
        """Import signal handlers when the app is ready."""
        pass
