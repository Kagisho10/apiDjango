from django.apps import AppConfig


class ItemsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "items"

def ready(self):
    import items.signals  # Import signals to ensure they are registered
    super().ready()  # Call the parent class's ready method
