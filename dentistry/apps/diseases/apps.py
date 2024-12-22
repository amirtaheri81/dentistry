from django.apps import AppConfig


class DiseasesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.diseases'
    verbose_name = 'مقالات'
    
    def ready(self):
        from . import signals
        return super().ready()