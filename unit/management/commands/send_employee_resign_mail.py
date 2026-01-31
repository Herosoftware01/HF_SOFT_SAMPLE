from django.core.management.base import BaseCommand
from unit.emp_mail import send_employee_resign_mail

class Command(BaseCommand):
    help = "Send employee resignation mail"

    def handle(self, *args, **kwargs):
        send_employee_resign_mail()
        self.stdout.write(self.style.SUCCESS("Resignation mail sent successfully"))
