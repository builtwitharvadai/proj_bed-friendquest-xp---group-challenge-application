"""
Groups app configuration for FriendQuest XP project.
"""
from django.apps import AppConfig


class GroupsConfig(AppConfig):
    """Configuration for the groups application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.groups"
    verbose_name = "Groups"

    def ready(self):
        """Import signal handlers when the app is ready."""
        pass
