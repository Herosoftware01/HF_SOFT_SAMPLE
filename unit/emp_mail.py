import os
from email.mime.image import MIMEImage
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from unit.models import Employeeresigndtls

def send_employee_resign_mail():
    pending_mails = Employeeresigndtls.objects.using('main').filter(mail_sent=False)

    if not pending_mails.exists():
        return

    data = (
        pending_mails.values(
            'code',
            'staff_emp',
            'hrwrkdtlsnew__name',
            'hrwrkdtlsnew__dept',
            'hrwrkdtlsnew__category',
            'hrwrkdtlsnew__photo'
        )
    )

    html_content = render_to_string(
        "resign/employee_resign_email.html",
        {"data": data}
    )

    email = EmailMultiAlternatives(
        subject="Employee Resignation Details",
        body="Employee Resignation Details",
        from_email=settings.EMAIL_HOST_USER,
        to=["herofashion3@gmail.com"],
    )

    email.attach_alternative(html_content, "text/html")

    for row in data:
        photo_path = row.get("hrwrkdtlsnew__photo")
        if not photo_path:
            continue

        filename = os.path.basename(photo_path)
        local_path = os.path.join(settings.STAFF_IMAGES_ROOT, filename)

        if os.path.exists(local_path):
            with open(local_path, "rb") as f:
                img = MIMEImage(f.read())
                cid = f"photo_{row['code']}"
                img.add_header("Content-ID", f"<{cid}>")
                img.add_header("Content-Disposition", "inline", filename=filename)
                email.attach(img)

    email.send()
    pending_mails.update(mail_sent=True)
