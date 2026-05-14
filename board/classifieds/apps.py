from django.apps import AppConfig


class ClassifiedsConfig(AppConfig):
    name = 'classifieds'

    def ready(self):
        import classifieds.signals

