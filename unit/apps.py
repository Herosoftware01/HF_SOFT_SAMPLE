# from django.apps import AppConfig


# class UnitConfig(AppConfig):
#     default_auto_field = 'django.db.models.BigAutoField'
#     name = 'unit'

#     def ready(self):
#         import threading
#         from .views import start_mail_scheduler
#         # Start scheduler only if not already started
#         if not getattr(self, 'scheduler_started', False):
#             start_mail_scheduler()
#             self.scheduler_started = True
    

# import os
from django.apps import AppConfig


class UnitConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'unit'

    # def ready(self):
    #     # 🔥 Prevent double execution in runserver
    #     if os.environ.get("RUN_MAIN") != "true":
    #         return

    #     from .views import start_mail_scheduler
    #     start_mail_scheduler()