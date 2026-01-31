from django.core.management.base import BaseCommand
from unit.mail_scheduler import send_pending_advances

class Command(BaseCommand):
    help = 'Send all pending advance request emails'

    def handle(self, *args, **options):
        send_pending_advances()