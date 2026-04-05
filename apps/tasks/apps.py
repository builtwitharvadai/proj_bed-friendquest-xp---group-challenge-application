"""
Tasks app configuration for FriendQuest XP project.
"""
from django.apps import AppConfig


class TasksConfig(AppConfig):
    """Configuration for the tasks application."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.tasks"
    verbose_name = "Tasks"

    def ready(self):
        """Import signal handlers when the app is ready."""
        pass
