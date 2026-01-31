
from django.shortcuts import render,redirect,get_object_or_404
from .models import TrsCdelPcs1,MasUnit,TrsCdelPcs21,MasTopbottom,VueDyeingRatenew,calendar_job,Advancereq,Employeeresigndtls,HrWrkdtlsnew
from collections import Counter
from django.http import JsonResponse
import json
from datetime import datetime
from django.utils import timezone
from django.http import HttpResponse
import threading
import time
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from roll.models import Empwisesal



def home(request):
    pcs21 = list(
        TrsCdelPcs21.objects.using('demo')
        .values('id', 'mbundid', 'mbappr')
    )

    ids = list(set(p["id"] for p in pcs21))
    start_dt = datetime(2025, 12, 20, 0, 0, 0)  # 09/12/2025 midnight
    
    pcs11_qs = TrsCdelPcs1.objects.using('demo').filter(id__in=ids,dt__gte=start_dt).values(

        'id','dt','unitid','jobno','tbid','lcid','totmastbdl','totweight',
        'totbdl','totpcs','del_remarks','vechno','ordsamid','cut_old',
    )

    pcs11_map = {row["id"]: row for row in pcs11_qs}

    unitids = list(set(row['unitid'] for row in pcs11_qs if row['unitid'] is not None))

    units_qs = MasUnit.objects.using('main').filter(unitcode__in=unitids).values('unitcode', 'unitname')
    units_map = {u['unitcode']: u['unitname'] for u in units_qs}

    data = []
    mbappr_zero_counter = Counter()
    for p21 in pcs21:
        p11 = pcs11_map.get(p21["id"], {})

        unitid = p11.get("unitid")

        unitname = units_map.get(unitid, "") if unitid is not None else ""

        row = {
            "id": p21["id"],
            "mbundid": p21["mbundid"],
            "mbappr": p21["mbappr"],
            "dt": p11.get("dt"),
            "unitid": unitid,
            "unitname": unitname, 
            "jobno": p11.get("jobno"),
            "tbid": p11.get("tbid"),
            "lcid": p11.get("lcid"),
            "totmastbdl": p11.get("totmastbdl"),
            "totweight": p11.get("totweight"),
            "totbdl": p11.get("totbdl"),
            "totpcs": p11.get("totpcs"),
            "del_remarks": p11.get("del_remarks"),
            "vechno": p11.get("vechno"),
            "ordsamid": p11.get("ordsamid"),
            "cut_old": p11.get("cut_old"),
        }

        data.append(row)

        if p21["mbappr"] == 0 and unitname is not None:
            mbappr_zero_counter[unitname] += 1


    unit_counts = dict(mbappr_zero_counter)

    return render(request, "unit/home.html", {
        "data": data,
        "unit_counts": unit_counts
    })


def allocate_unit(request, unitname):
    # Convert UNIT-1 → Unit-1
    db_unit = unitname.replace("UNIT", "Unit")

    # Check session login
    logged_unit = request.session.get("unit_logged")

    # If not logged OR logged into wrong unit → deny access
    if logged_unit != db_unit:
        return redirect("/unit/") 
    # Optional: get mbundid filter from query param
    mbundid_filter = request.GET.get("mbundid")

    # Get pcs21 with mbappr = 0
    pcs21_qs = TrsCdelPcs21.objects.using('demo').filter(mbappr=0)
    
    if mbundid_filter:
        pcs21_qs = pcs21_qs.filter(mbundid=mbundid_filter)

    pcs21_qs = pcs21_qs.values('id', 'mbundid', 'mbappr')
    
    ids = [p['id'] for p in pcs21_qs]
    start_dt = datetime(2025, 12, 20, 0, 0, 0)  # 09/12/2025 midnight
    pcs11_qs = TrsCdelPcs1.objects.using('demo').filter(id__in=ids,dt__gte=start_dt).values(
        'id','dt','unitid','jobno','tbid','lcid','totmastbdl','totweight',
        'totbdl','totpcs','del_remarks','vechno','ordsamid','cut_old'
    )
    
    pcs11_map = {row['id']: row for row in pcs11_qs}

    unitids = set(row['unitid'] for row in pcs11_qs if row['unitid'] is not None)
    units_qs = MasUnit.objects.using('main').filter(unitcode__in=unitids).values('unitcode', 'unitname')
    units_map = {u['unitcode']: u['unitname'] for u in units_qs}
    
    unitid = None
    for uid, uname in units_map.items():
        if uname == unitname:
            unitid = uid
            break
    
    # Fetch all topbottoms in advance
    tbids = set(row['tbid'] for row in pcs11_qs if row['tbid'] is not None)
    topbottom_map = dict(MasTopbottom.objects.using('main')
                         .filter(topbottom_id__in=tbids)
                         .values_list('topbottom_id', 'topbottom_des'))

    records = []
    for p21 in pcs21_qs:
        p11 = pcs11_map.get(p21['id'], {})
        # unitid = p11.get('unitid')
        unitid_row = p11.get('unitid')
        unitname_db = units_map.get(unitid_row, "")
        if unitname_db != unitname:
            continue

        tb_des = topbottom_map.get(p11.get('tbid'))

        row = {
            "id": p21["id"],
            "mbundid": p21["mbundid"],
            "mbappr": p21["mbappr"],
            "dt": p11.get("dt"),
            "unitid": unitid_row,
            "unitname": unitname_db,
            "jobno": p11.get("jobno"),
            # "tbid": p11.get("tbid"),
            "tbid": tb_des,
            "lcid": p11.get("lcid"),
            "totmastbdl": p11.get("totmastbdl"),
            "totweight": p11.get("totweight"),
            "totbdl": p11.get("totbdl"),
            "totpcs": p11.get("totpcs"),
            "del_remarks": p11.get("del_remarks"),
            "vechno": p11.get("vechno"),
            "ordsamid": p11.get("ordsamid"),
            "cut_old": p11.get("cut_old"),
        }
        records.append(row)

    total_dc_filtered = len(set(record['id'] for record in records))

    dc_counts = Counter(record['id'] for record in records)

    dc_counts_list = sorted([[k, v] for k, v in dc_counts.items()])

    return render(request, "unit/allocate.html", {
        "unitname": unitname,
        "unitid": unitid,
        "records": records,
        "count": len(records),
        "mbundid_filter": mbundid_filter or "",
        "total_dc":total_dc_filtered,
        "dc_counts": dc_counts_list,
    })



from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def approve_bundle(request):
    if request.method == "POST":
        mbundid = request.POST.get("mbundid")
        current_unitid = int(request.POST.get("unitid"))

        print("bundle and unit id is ", mbundid , current_unitid)

        try:
            # Step 1: Get pcs21 record
            pcs21 = TrsCdelPcs21.objects.using('demo').get(mbundid=mbundid)
        except TrsCdelPcs21.DoesNotExist:
            return JsonResponse({"status": "error", "message": f"Bundle {mbundid} not found"}, status=404)

        # Step 2: Get corresponding pcs1 record
        try:
            pcs1 = TrsCdelPcs1.objects.using('demo').get(id=pcs21.id)
            unit = MasUnit.objects.using('main').get(unitcode=pcs1.unitid)
            unit_name = unit.unitname
        except TrsCdelPcs1.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Matching record not found in pcs1"}, status=404)

        # Step 3: Check unitid
        if pcs1.unitid != current_unitid:
            return JsonResponse({"status": "error", "message": f"This bundle {mbundid} belongs to another unit: {unit_name}"}, status=400)

        # Step 4: Approve or show already approved
        if pcs21.mbappr == 1:
            return JsonResponse({
                "status": "warning",
                "message": f"This bundle {mbundid} already approved"
            }, status=200)
        
        pcs21.mbappr = 1
        pcs21.save(using='demo')

        return JsonResponse({"status": "success", "message": f"Bundle {mbundid} approved successfully"})

    return JsonResponse({"status": "error", "message": "Invalid request"}, status=400)




from .models import Unituser

def create_unit_user(request):
    # Get unit choices from the model
    unit_choices = [choice[0] for choice in Unituser.UNIT_CHOICES]

    if request.method == "POST":
        unit_name = request.POST.get("unit_name")
        user_id = request.POST.get("user_id")
        password = request.POST.get("password")

        Unituser.objects.create(
            unit_name=unit_name,
            user_id=user_id,
            password=password
        )
        return redirect("create_unit_user")  # optional success page

    return render(request, "unit/create_user.html", {"unit_choices": unit_choices})



from django.http import JsonResponse


def unit_login_api(request):
    if request.method == "POST":
        data = json.loads(request.body)

        unit = data.get("unit")   # UNIT-1
        user_id = data.get("user_id")
        password = data.get("password")

        # Convert from UNIT-1 → Unit-1
        db_unit = unit.replace("UNIT", "Unit")

        # Validate
        if Unituser.objects.filter(unit_name=db_unit, user_id=user_id, password=password).exists():
            request.session["unit_logged"] = db_unit   # Save login
            return JsonResponse({"status": "success"})
        
        return JsonResponse({"status": "error", "message": "Invalid login"})

    return JsonResponse({"status": "invalid"})


# def dyeing(request):
#     data = VueDyeingRatenew.objects.using("test").order_by("-date").all()
#     return render(request, "unit/dyeing.html", {"data": data})



from django.core.paginator import Paginator
from django.http import JsonResponse
from django.shortcuts import render
from .models import VueDyeingRatenew
from django.db.models import Sum

def dyeing(request):
    return render(request, "unit/dyeing.html")

def dyeing_data(request):
    # Get filter parameters
    color = request.GET.get('color')
    supplier = request.GET.get('supplier')
    job = request.GET.get('job')
    fabric = request.GET.get('fabric')
    from_date = request.GET.get('fromDate')
    to_date = request.GET.get('toDate')
    page = int(request.GET.get('page', 1))
    per_page = int(request.GET.get('per_page', 1000))

    qs = VueDyeingRatenew.objects.using("test").all()

    # Apply filters
    if color:
        qs = qs.filter(clr__icontains=color)
    if supplier:
        qs = qs.filter(supplier__icontains=supplier)
    if job:
        qs = qs.filter(orderno__icontains=job)
    if fabric:
        qs = qs.filter(fabric__icontains=fabric)
    if from_date:
        qs = qs.filter(date__gte=from_date)
    if to_date:
        qs = qs.filter(date__lte=to_date)

    total_rows = VueDyeingRatenew.objects.using("test").count()
    filtered_rows = qs.count()

    totals = qs.aggregate(
        total_rolls=Sum('rolls'),
        total_weight=Sum('wgt')
    )

    paginator = Paginator(qs.order_by('-date'), per_page)
    page_obj = paginator.get_page(page)

    data = list(page_obj.object_list.values(
        'rowno', 'prs', 'clr', 'date', 'supplier', 'no', 'orderno', 'fabric',
        'lotno', 'rolls', 'wgt', 'mdapprovedrate', 'red', 'green', 'blue'
    ))

    for d in data:
        if d['date']:
            d['date'] = d['date'].isoformat()

    # Get dropdown options from **all data in DB**
    colors = list(VueDyeingRatenew.objects.using("test").values_list('clr', flat=True).distinct().order_by('clr'))
    suppliers = list(VueDyeingRatenew.objects.using("test").values_list('supplier', flat=True).distinct().order_by('supplier'))
    jobs = list(VueDyeingRatenew.objects.using("test").values_list('orderno', flat=True).distinct().order_by('orderno'))
    fabrics = list(VueDyeingRatenew.objects.using("test").values_list('fabric', flat=True).distinct().order_by('fabric'))
    print("colors", colors)
    return JsonResponse({
        'data': data,
        'total_rows': total_rows,
        'filtered_rows': filtered_rows,
        'total_rolls': totals['total_rolls'] or 0,
        'total_weight': totals['total_weight'] or 0,
        'page': page,
        'per_page': per_page,
        'num_pages': paginator.num_pages,
        'colors': colors,
        'suppliers': suppliers,
        'jobs': jobs,
        'fabrics': fabrics
    })


from .models import OrdOrderOms11

def dyeing_order_panda(request):
    orderno = request.GET.get("orderno")
    print("orderno==", orderno)

    queryset = (
        OrdOrderOms11.objects
        .using('demo1')
        .filter(orderno=orderno)   # or correct field name
        .values()
    )

    data = []
    for obj in queryset:
        raw_path = obj.get('mainimagepath')

        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""

        data.append(obj)

    # if single record expected, return first object
    return JsonResponse(data[0] if data else {}, safe=False)




from datetime import timedelta

def calendar(request):
    selected_unit = request.GET.get("unit")
    jobs = calendar_job.objects.using("demo").all()
    if selected_unit:
        jobs = jobs.filter(unit=selected_unit)

    events = {}

    for job in jobs:
        day_qtys = [
            int(job.day1) if job.day1 else 0,
            int(job.day2) if job.day2 else 0,
            int(job.day3) if job.day3 else 0
        ]

        # parse leave dates from database
        leave_dates = set()
        if job.leave_dates:
            for d in job.leave_dates.split(","):
                d = d.strip()
                if d:
                    leave_dates.add(datetime.strptime(d, "%Y-%m-%d").date())

        remaining_qty = job.total_qty
        current_date = job.from_date
        day_index = 0
        assigned_days = []

        # assign quantities per day
        while remaining_qty > 0:
            if current_date in leave_dates:
                current_date += timedelta(days=1)
                continue

            if day_index < len(day_qtys):
                day_limit = day_qtys[day_index]
            else:
                day_limit = day_qtys[-1] if day_qtys[-1] > 0 else 1

            assign_qty = min(day_limit, remaining_qty)
            assigned_days.append((current_date, assign_qty))
            remaining_qty -= assign_qty
            current_date += timedelta(days=1)
            day_index += 1

        # Add events to calendar
        for i, (date, qty) in enumerate(assigned_days):
            date_key = date.strftime("%Y-%m-%d")
            label = f"{job.job_no}({job.product}) - {job.lines} - {qty}"
            
            # Last assigned day gets (S)
            if i == len(assigned_days) - 1:
                label += " (S)"
                

            events.setdefault(date_key, []).append(label)

        # Add finishing day (F) if finishing_day exists
        if job.finishing_day:
            finish_date = assigned_days[-1][0] + timedelta(days=job.finishing_day)
            finish_key = finish_date.strftime("%Y-%m-%d")
            events.setdefault(finish_key, []).append(f"{job.job_no}({job.product}) - {job.total_qty} (F)")

    context = {
        "events_json": json.dumps(events),
        "units": calendar_job.objects.using("demo").values_list("unit", flat=True).distinct(),
        "selected_unit": selected_unit
    }

    return render(request, "unit/calendar.html", context)



def job_form_view(request):
    result = None
    units = [1, 2, 3, 4, 5]

    post_data = {}
    if request.method == "POST":
        post_data = request.POST  # save POST for the template

        # parse leave dates
        leave_dates_list = request.POST.getlist("leave_dates")
        leave_dates_python = [datetime.strptime(d, "%Y-%m-%d").date() for d in leave_dates_list]
        leave_dates_set = set(leave_dates_python)

        # assign days logic
        assigned_days = []
        remaining_qty = int(request.POST.get("total_qty", 0))
        current_date = datetime.strptime(request.POST.get("from_date"), "%Y-%m-%d").date()
        day_qtys = [
            int(request.POST.get("day1") or 0),
            int(request.POST.get("day2") or 0),
            int(request.POST.get("day3") or 0),
        ]
        day_index = 0
        iterations = 0
        max_iterations = 1000

        while remaining_qty > 0 and iterations < max_iterations:
            if current_date in leave_dates_set:
                current_date += timedelta(days=1)
                iterations += 1
                continue
            day_limit = day_qtys[day_index] if day_index < len(day_qtys) else day_qtys[-1] or 1
            assign_qty = min(day_limit, remaining_qty)
            assigned_days.append((current_date, assign_qty))
            remaining_qty -= assign_qty
            current_date += timedelta(days=1)
            day_index += 1
            iterations += 1

        last_assigned_date = assigned_days[-1][0] if assigned_days else current_date

        # handle finishing_day optional
        finishing_day_str = request.POST.get("finishing_day")
        if finishing_day_str:
            finishing_day_int = int(finishing_day_str)
            finish_date_to_show = last_assigned_date + timedelta(days=finishing_day_int)
        else:
            finishing_day_int = None
            finish_date_to_show = None

        if request.POST.get("confirm_save") == "1":
            calendar_job.objects.using("demo").create(
                unit=int(request.POST.get("unit")),
                lines=",".join(request.POST.getlist("lines")),
                job_no=request.POST.get("job_no"),
                product=request.POST.get("product"),
                color=request.POST.get("color"),
                total_qty=int(request.POST.get("total_qty")),
                from_date=datetime.strptime(request.POST.get("from_date"), "%Y-%m-%d").date(),
                day1=str(request.POST.get("day1")),
                day2=str(request.POST.get("day2")),
                day3=str(request.POST.get("day3")),
                finishing_day=int(finishing_day_str) if finishing_day_str else 0,
                finish_date=finish_date_to_show,
                leave_dates=",".join([d.strftime("%Y-%m-%d") for d in leave_dates_python])
            )
            return redirect("/unit/calendar")

        result = {
            "job_no": request.POST.get("job_no"),
            "finish_date": finish_date_to_show,
            "finishing_day": finishing_day_int,
            "assigned_days": assigned_days,
            "leave_dates": leave_dates_set,
        }

    return render(request, "unit/job_form.html", {"result": result, "units": units, "post_data": post_data})


def job_list(request):
    jobs = calendar_job.objects.using("demo").all().order_by("-id")
    return render(request, "unit/job_list.html", {"jobs": jobs})

def job_delete(request, id):
    job = get_object_or_404(calendar_job.objects.using("demo"), id=id)
    job.delete()
    return redirect("job_list")


########### Accounts Email Advance Request ###########


def advance_request(request):
    # data = Advancereq.objects.using('demo').all()
    data = Advancereq.objects.using('demo').all()

    for entry in data:
        entry.photo = ""

        emp = (
            Empwisesal.objects.using('main')
            .filter(code=entry.empid)
            .values('photo')
            .first()
        )

        if emp and emp.get('photo'):
            filename = emp['photo'].split('\\')[-1]
            entry.photo = f"https://app.herofashion.com/all_image/{filename}"

        print("Advance Entry:", entry.entryno, "Photo:", entry.photo)

    return render(
        request,
        "advance_email/advance_request.html",
        {'data': data}
    )

HR_EMAILS = ["hr@herofashion.com","hrm@herofashion.com","accounts@herofashion.com","design@herofashion.com"]

# HR_EMAILS = ["herofashion3@gmail.com","design@herofashion.com"]

# def send_advance_status_mail(entry, action):
#     print("📧 Sending mail for:", entry.entryno, action)

#     # DEFAULT VALUES
#     entry.photo = ""
#     entry.name = ""
#     entry.dept = ""

#     # FETCH EMPLOYEE DETAILS
#     emp = (
#         Empwisesal.objects.using("main")
#         .filter(code=entry.empid)
#         .values("photo", "name", "dept")
#         .first()
#     )

#     if emp:
#         if emp.get("photo"):
#             filename = emp["photo"].split("\\")[-1]
#             entry.photo = f"https://app.herofashion.com/staff_images/{filename}"

#         entry.name = emp.get("name", "")
#         entry.dept = emp.get("dept", "")

#     subject = f"Advance Request {action} - Entry {entry.entryno}"

#     html_content = render_to_string(
#         "advance_email/advance_status.html",
#         {
#             "entry": entry,
#             "action": action,
#         }
#     )

#     email = EmailMultiAlternatives(
#         subject=subject,
#         body="Please view this email in HTML format.",
#         from_email=settings.DEFAULT_FROM_EMAIL,
#         to=HR_EMAILS,
#     )
#     email.attach_alternative(html_content, "text/html")
#     email.send()



from email.mime.image import MIMEImage
from django.core.mail import EmailMultiAlternatives
import os

def send_advance_status_mail(entry, action):
    print("📧 Sending mail for:", entry.entryno, action)

    # DEFAULT VALUES
    entry.photo = ""
    entry.name = ""
    entry.dept = ""

    # FETCH EMPLOYEE DETAILS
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

    subject = f"Advance Request {action} - Entry {entry.entryno}"

    html_content = render_to_string(
        "advance_email/advance_status.html",
        {
            "entry": entry,
            "action": action,
        }
    )

    email = EmailMultiAlternatives(
        subject=subject,
        body="Please view this email in HTML format.",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=HR_EMAILS,
    )
    email.attach_alternative(html_content, "text/html")

    # Attach inline photo
    if cid_photo and local_path:
        with open(local_path, 'rb') as f:
            img = MIMEImage(f.read())
            img.add_header('Content-ID', f"<{cid_photo}>")
            img.add_header('Content-Disposition', 'inline', filename=filename)
            email.attach(img)

    email.send()



def confirm_advance(request, pk):
    entry = get_object_or_404(Advancereq.objects.using('demo'), pk=pk)

    if entry.status is None:
        entry.status = 'Y'
        entry.status_dt = timezone.now()
        entry.save(using='demo')

        try:
            send_advance_status_mail(entry, "CONFIRMED")
        except Exception as e:
            print("MAIL ERROR:", e)

        message = "Advance request confirmed ✅"
    else:
        message = "Action not allowed."

    return HttpResponse(f"""
        <script>
            alert("{message}");
            window.close();
        </script>
    """)


def reject_advance(request, pk):
    entry = get_object_or_404(Advancereq.objects.using('demo'), pk=pk)
    if entry.status is None:
        entry.status = 'N'
        entry.status_dt = timezone.now()
        entry.save(using='demo')
        send_advance_status_mail(entry, "REJECTED")
        message = "Advance request rejected ❌"
    else:
        message = f"Action not allowed: request already { 'confirmed' if entry.status == 'Y' else 'rejected' if entry.status == 'N' else entry.status }."

    html = f"""
    <script>
        alert("{message}");
        window.close();
    </script>
    """
    return HttpResponse(html)

from django.db import transaction

# def send_pending_advances():
#     pending_entries = Advancereq.objects.using("demo").filter(
#         mail_sent=False,
#         status__isnull=True,
#     )

#     for entry in pending_entries:
#         subject = f"Advance Request Notification - Entry {entry.entryno}"
#         recipient = ['tdhanasekaran202@gmail.com']
#         # MARK SENT FIRST (PREVENT DUPLICATE)
#         entry.mail_sent = True
#         entry.save(using="demo", update_fields=["mail_sent"])

#         entry.photo = ""
#         entry.name = ""
#         entry.dept = ""

#         emp = (
#             Empwisesal.objects.using("main")
#             .filter(code=entry.empid)
#             .values("photo", "name", "dept")
#             .first()
#         )

#         if emp:
#             if emp.get("photo"):
#                 filename = emp["photo"].split("\\")[-1]
#                 entry.photo = (
#                     f"https://app.herofashion.com/staff_images/{filename}"
#                 )
#             entry.name = emp.get("name", "")
#             entry.dept = emp.get("dept", "")

#         confirm_url = (
#             f"{settings.BASE_URL}/unit/advance/{entry.pk}/confirm/"
#         )
#         reject_url = (
#             f"{settings.BASE_URL}/unit/advance/{entry.pk}/reject/"
#         )

#         html_content = render_to_string(
#             "advance_email/advance_request.html",
#             {
#                 "entry": entry,
#                 "confirm_url": confirm_url,
#                 "reject_url": reject_url,
#             },
#         )

#         email = EmailMultiAlternatives(
#             subject=f"Advance Request Notification - Entry {entry.entryno}",
#             body="Please view this email in HTML format.",
#             from_email=settings.DEFAULT_FROM_EMAIL,
#             # to=['anush@herofashion.com','tdhanasekaran202@gmail.com'],
#             to=['tdhanasekaran202@gmail.com'],
#         )
#         email.attach_alternative(html_content, "text/html")
#         email.send(fail_silently=False)



# def start_mail_scheduler():
#     def run():
#         while True:
#             send_pending_advances()
#             time.sleep(10)  # 10 seconds (safe)

#     thread = threading.Thread(target=run)
#     thread.daemon = True
#     thread.start()


########## Accounts Email Advance Request End ##########



############## Employee Resign Start ##############


# def employee_resign(request):
#     data = Employeeresigndtls.objects.using('main').all()
#     return render(request,"resign/employee_resign.html",{"data": data})


from django.core.mail import EmailMultiAlternatives

from django.core.mail import send_mail
def employee_resign(request):
    pending_mails = Employeeresigndtls.objects.using('main').filter(mail_sent=False)

    data = (
        Employeeresigndtls.objects.using('main')
        .filter(mail_sent=False)
        .values(
            'code',
            'staff_emp',
            'hrwrkdtlsnew__name',
            'hrwrkdtlsnew__dept',
            'hrwrkdtlsnew__category',
            'hrwrkdtlsnew__photo'
        )
    )

    if not pending_mails.exists():
        return render(request, "resign/employee_resign.html", {"data": data})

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

    # ✅ Attach images INLINE (CID)
    for row in data:
        photo_path = row.get("hrwrkdtlsnew__photo")
        if not photo_path:
            continue

        filename = os.path.basename(photo_path)
        local_path = os.path.join(settings.STAFF_IMAGES_ROOT, filename)

        if os.path.exists(local_path):
            with open(local_path, "rb") as f:
                mime_image = MIMEImage(f.read())
                cid = f"photo_{row['code']}"
                mime_image.add_header("Content-ID", f"<{cid}>")
                mime_image.add_header("Content-Disposition", "inline", filename=filename)
                email.attach(mime_image)

    email.send()

    pending_mails.update(mail_sent=True)

    return render(request, "resign/employee_resign.html", {"data": data})

############## Employee Resign End ##############



#########  Machine App #############


def m_dash (request):
    return render(request, "machineapp/dashboard.html")


def transfer (request):
    return render(request, "machineapp/transfer.html")


def service (request):
    return render(request, "machineapp/service.html")


