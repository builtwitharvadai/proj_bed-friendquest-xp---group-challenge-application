"""
Challenges app configuration for FriendQuest XP project.
"""
from django.apps import AppConfig


class ChallengesConfig(AppConfig):
    """Configuration for the challenges application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.challenges"
    verbose_name = "Challenges"

    def ready(self):
        """Import signal handlers when the app is ready."""
        pass
