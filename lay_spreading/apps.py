from django.apps import AppConfig
# import threading


class LaySpreadingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'lay_spreading'


    # def ready(self):
    #     from . import scale_reader

    #     if not getattr(scale_reader, "thread_started", False):
    #         t = threading.Thread(target=scale_reader.read_scale, daemon=True)
    #         t.start()
    #         scale_reader.thread_started = True



