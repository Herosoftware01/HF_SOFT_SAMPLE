# # unit/mail_scheduler.py
# from django.conf import settings
# from django.template.loader import render_to_string
# from django.core.mail import EmailMultiAlternatives,MIMEImage
# from .models import Advancereq
# from roll.models import Empwisesal
# import logging

# logger = logging.getLogger('unit')

# def send_pending_advances():
#     pending_entries = Advancereq.objects.using("demo").filter(
#         mail_sent=False,
#         status__isnull=True,
#     )

#     logger.info(f"Found {pending_entries.count()} pending entries")

#     for entry in pending_entries:
#         try:
#             entry.mail_sent = True
#             entry.save(using="demo", update_fields=["mail_sent"])

#             entry.photo = ""
#             entry.name = ""
#             entry.dept = ""

#             emp = (
#                 Empwisesal.objects.using("main")
#                 .filter(code=entry.empid)
#                 .values("photo", "name", "dept")
#                 .first()
#             )

#             if emp:
#                 if emp.get("photo"):
#                     filename = emp["photo"].split("\\")[-1]
#                     entry.photo = f"https://app.herofashion.com/staff_images/{filename}"
#                 entry.name = emp.get("name", "")
#                 entry.dept = emp.get("dept", "")

#             confirm_url = f"{settings.BASE_URL}/unit/advance/{entry.pk}/confirm/"
#             reject_url = f"{settings.BASE_URL}/unit/advance/{entry.pk}/reject/"

#             html_content = render_to_string(
#                 "advance_email/advance_request.html",
#                 {
#                     "entry": entry,
#                     "confirm_url": confirm_url,
#                     "reject_url": reject_url,
#                 },
#             )

#             email = EmailMultiAlternatives(
#                 subject=f"Advance Request Notification - Entry {entry.entryno}",
#                 body="Please view this email in HTML format.",
#                 from_email=settings.DEFAULT_FROM_EMAIL,
#                 to=['anush@herofashion.com','tdhanasekaran202@gmail.com'],
#             )
#             email.attach_alternative(html_content, "text/html")
#             email.send(fail_silently=False)

#             logger.info(f"✅ Email sent for Entry {entry.entryno}")

#         except Exception:
#             logger.exception(f"❌ Failed to send email for Entry {entry.entryno}")




# unit/mail_scheduler.py
# unit/mail_scheduler.py
from django.conf import settings
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives
from email.mime.image import MIMEImage
from .models import Advancereq
from roll.models import Empwisesal
import logging
import os

logger = logging.getLogger('unit')


def send_pending_advances():
    # Fetch pending advance requests
    pending_entries = Advancereq.objects.using("demo").filter(
        mail_sent=False,
        status__isnull=True,
    )

    logger.info(f"Found {pending_entries.count()} pending entries")

    for entry in pending_entries:
        try:
            # Mark mail_sent True
            entry.mail_sent = True
            entry.save(using="demo", update_fields=["mail_sent"])

            entry.photo = None
            entry.name = ""
            entry.dept = ""

            # Fetch employee info
            emp = (
                Empwisesal.objects.using("main")
                .filter(code=entry.empid)
                .values("photo", "name", "dept")
                .first()
            )

            cid_photo = None
            local_path = None

            if emp:
                entry.name = emp.get("name", "")
                entry.dept = emp.get("dept", "")

                if emp.get("photo"):
                    filename = emp["photo"].split("\\")[-1]
                    local_path = os.path.join(settings.STAFF_IMAGES_ROOT, filename)
                    if os.path.exists(local_path):
                        cid_photo = f"photo_{entry.pk}"
                        entry.photo = cid_photo  # used in template as <img src="cid:...">

            # Build confirm/reject URLs
            confirm_url = f"{settings.BASE_URL}/unit/advance/{entry.pk}/confirm/"
            reject_url = f"{settings.BASE_URL}/unit/advance/{entry.pk}/reject/"

            # Render HTML email
            html_content = render_to_string(
                "advance_email/advance_request.html",
                {
                    "entry": entry,
                    "confirm_url": confirm_url,
                    "reject_url": reject_url,
                },
            )

            # Create email
            email = EmailMultiAlternatives(
                subject=f"Advance Request Notification - Entry {entry.entryno}",
                body="Please view this email in HTML format.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=['anush@herofashion.com'],  # Replace with recipients
            )

            email.attach_alternative(html_content, "text/html")

            # Attach inline photo if available
            if cid_photo and local_path:
                with open(local_path, 'rb') as f:
                    img = MIMEImage(f.read())
                    img.add_header('Content-ID', f"<{cid_photo}>")
                    img.add_header('Content-Disposition', 'inline', filename=filename)
                    email.attach(img)

            # Send email
            email.send(fail_silently=False)
            logger.info(f"✅ Email sent for Entry {entry.entryno}")

        except Exception:
            logger.exception(f"❌ Failed to send email for Entry {entry.entryno}")
