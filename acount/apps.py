from django.apps import AppConfig


class AcountConfig(AppConfig):
    name = 'acount'
    def ready(self):
        from . import signals
