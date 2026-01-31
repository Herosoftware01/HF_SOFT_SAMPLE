import calendar
from django.shortcuts import render
from django.http import JsonResponse 
from .models import AttUnt,BillAge,Empjoin,AttStaff,BillPass,BillMdapprove,Holiday,EmbAbsetnt,LabAtt,StaffAtt,StaffAbsent
from django.utils import timezone
from .models import VueOverall1,ResignDtls
from django.conf import settings
import os
from django.db.models import Sum, Count, Q,DateField, When,Case
from django.db.models.functions import TruncDate, TruncDay,Cast
from datetime import datetime, timedelta, date,timezone as dt_timezone
from dateutil.relativedelta import relativedelta
from collections import defaultdict
from django.core.paginator import Paginator
from itertools import groupby
from django.db.models import F, IntegerField,Value,CharField,ExpressionWrapper
from django.db.models.functions import Coalesce, Now

 
def mothly_attendance(request):
    return render(request, 'hr/monthly_att.html')



# -----------------------------------------------------------
#  GET FRIDAY → THURSDAY RANGE
# -----------------------------------------------------------
def get_friday_thursday_range(reference_date=None):
    if reference_date is None:
        reference_date = datetime.now().date()
    current_weekday = reference_date.weekday()
    
    # Find last Friday
    if current_weekday >= 4:
        days_since_last_friday = current_weekday - 4
    else:
        days_since_last_friday = current_weekday + 3
    last_friday = reference_date - timedelta(days=days_since_last_friday)

    # Find this Thursday
    if current_weekday <= 3:
        days_until_thursday = 3 - current_weekday
    else:
        days_until_thursday = 10 - current_weekday
    this_thursday = reference_date + timedelta(days=days_until_thursday)
    return last_friday, this_thursday

# --- Main Dashboard View ---
def attendance(request):
    dept = request.GET.get('dept', 'ALL')
    start_date_str = request.GET.get('startDate')
    end_date_str = request.GET.get('endDate')

    queryset = AttUnt.objects.using('demo').all()

    if dept == "ALL":
        queryset = queryset.filter(dept__iexact="All")
    else:
        queryset = queryset.filter(dept__iexact=dept)

    if not start_date_str or not end_date_str:
        start_date, end_date = get_friday_thursday_range()
    else:
        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
            end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()
        except ValueError:
            start_date, end_date = get_friday_thursday_range()

    queryset = queryset.filter(dt__date__range=[start_date, end_date])

    # Aggregating
    data_qs = queryset.values('dt').annotate(
        total=Sum('onroll'),
        tail_onr=Sum('tail_onr'),
        ntail_onr=Sum('ntail_onr'),
        present=Sum('present'),
        tailor=Sum('tailor'),
        n_tailor=Sum('n_tailor'),
        absent=Sum('absent'),
        tabsent=Sum('tabsent'),
        ntabsent=Sum('ntabsent'),
        le=Sum('le'),
        tlv=Sum('tlv'),
        ntlv=Sum('ntlv'),
    ).order_by('dt')

    response_data = []
    for row in data_qs:
        total = row['total'] or 0
        present = row['present'] or 0
        absent = row['absent'] or 0
        le = row['le'] or 0
        tlv = row['tlv'] or 0
        ntlv = row['ntlv'] or 0

        def get_pct(part, whole):
            return round((part / whole) * 100) if whole else 0

        response_data.append({
            "date": row["dt"].strftime("%Y-%m-%d"),
            "total": total,
            "present": present,
            "present_pct": get_pct(present, total),
            "absent": absent,
            "absent_pct": get_pct(absent, total),
            "le": le,
            "le_pct": get_pct(le, total),
            "tlv": tlv,
            "tlv_pct": get_pct(tlv, total),
            "ntlv": ntlv,
            "ntlv_pct": get_pct(ntlv, total),
            "tail_onr": row["tail_onr"] or 0,
            "ntail_onr": row["ntail_onr"] or 0,
            "tailor": row["tailor"] or 0,
            "n_tailor": row["n_tailor"] or 0,
            "tabsent": row["tabsent"] or 0,
            "ntabsent": row["ntabsent"] or 0,
        })

    # Fetch Holidays
    holidays_qs = Holiday.objects.using('main').filter(
        dt__date__range=[start_date, end_date]
    ).values('dt', 'descr')
    holiday_dict = {h['dt'].strftime("%Y-%m-%d"): h['descr'] for h in holidays_qs}

    return render(request, "hr/attendance.html", {
        "data": response_data,
        "unit": dept,
        "default_start": start_date.strftime("%Y-%m-%d"),
        "default_end": end_date.strftime("%Y-%m-%d"),
        "holidays": holiday_dict,
    })

# --- NEW: Present Details API View ---

def present_details(request):
    try:
        date_str = request.GET.get('date')
        dept = request.GET.get('dept', 'ALL')

        qs = LabAtt.objects.using('demo1').all()

        # Date filter
        if date_str:
            sel_date = datetime.strptime(date_str, "%Y-%m-%d").date()
            qs = qs.filter(date__date=sel_date)

        # Department filter
        if dept != 'ALL':
            qs = qs.filter(rel_code_name__iexact=dept)

        # Present only
        qs = qs.filter(intime__isnull=False)

        # ✅ DISTINCT employees (SQL Server safe)
        qs = qs.values(
            'code_emb_attendance_fact',
            'name',
            'dept',
            'emppic',
            'category'
        ).distinct().order_by('name')

        data = []
        for emp in qs:
            photo_url = None
            if emp['emppic']:
                filename = os.path.basename(str(emp['emppic']))
                photo_url = f"http://app.herofashion.com/staff_images/{filename}"

            data.append({
                'code': emp['code_emb_attendance_fact'],
                'name': emp['name'],
                'dept': emp['dept'],
                'category': emp['category'],
                'photo': photo_url
            })

        return JsonResponse({'data': data})

    except Exception as e:
        print("🔥 present_details error:", e)
        return JsonResponse({'error': str(e)}, status=500)

def abs_details(request):
    """
    API View to fetch absent details for the modal.
    """
    try:
        # 1. Get parameters from the request
        date_str = request.GET.get('date')
        dept = request.GET.get('dept', 'ALL')
        
        # 2. Start with the base queryset
        queryset = EmbAbsetnt.objects.using('demo').all()
        
        # 3. APPLY DATE FILTER (Critical Step)
        # We use __date to filter the DateTimeField by a date string (YYYY-MM-DD)
        if date_str:
            queryset = queryset.filter(dt__date=date_str)

        # 4. Apply Dept Filter
        if dept != 'ALL':
            queryset = queryset.filter(dept__iexact=dept)
            
        data = []
        for emp in queryset:
            # Handle photo URL safely
            photo_url = None
            if emp.photo and isinstance(emp.photo, str):
                try:
                    filename = os.path.basename(emp.photo)
                    # Update this domain to match your actual media server
                    photo_url = f"http://app.herofashion.com/staff_images/{filename}" 
                except Exception:
                    photo_url = None
            
            # 5. Build the data dictionary
            data.append({
                'date': emp.dt.strftime("%Y-%m-%d") if emp.dt else "",
                'code': emp.code,
                'name': emp.name,
                'dept': emp.dept,
                'category': emp.category,
                'photo': photo_url,
                # Added 's' from your model (Status?)
                'status': emp.s, 
                # Note: 'category' and 'mobile' are NOT in your EmbAbsetnt model. 
                # If you add them to the model later, uncomment lines below:
                # 'category': emp.category, 
                # 'mobile': emp.mobile,
            })
            
        return JsonResponse({'status': 'success', 'data': data})

    except Exception as e:
        print(f"Server Error in abs_details: {e}")
        return JsonResponse({'status': 'error', 'message': str(e)}, status=500)
    


def oneday(request):
    day_str = request.GET.get('date')
    if day_str:
        try:
            day = datetime.strptime(day_str, "%Y-%m-%d").date()
        except ValueError:
            day = datetime.now().date()
    else:
        day = datetime.now().date()

    dept_filter = request.GET.get('dept', 'ALL')

    # Query setup
    queryset = AttUnt.objects.using("demo").filter(dt__date=day)

    if dept_filter != 'ALL':
        queryset = queryset.filter(dept__iexact=dept_filter)

    # Aggregate all fields including Leave and Tailor metrics
    units_qs = queryset.values('dept').annotate(
        total=Sum('onroll'),
        present=Sum('present'),
        absent=Sum('absent'),
        le=Sum('le'),
        tlv=Sum('tlv'),
        ntlv=Sum('ntlv'),
    ).order_by('dept')

    unit_data = []
    for row in units_qs:
        total = row['total'] or 0
        
        def get_pct(part):
            p = part or 0
            return round((p / total) * 100) if total > 0 else 0

        unit_data.append({
            'unit': row['dept'],
            'total': total,
            'present': row['present'] or 0,
            'present_pct': get_pct(row['present']),
            'absent': row['absent'] or 0,
            'absent_pct': get_pct(row['absent']),
            'le': row['le'] or 0,
            'le_pct': get_pct(row['le']),
            'tlv': row['tlv'] or 0,
            'tlv_pct': get_pct(row['tlv']),
            'ntlv': row['ntlv'] or 0,
            'ntlv_pct': get_pct(row['ntlv']),
        })

    return render(request, 'hr/oneday.html', {
        "unit_data": unit_data,
        "day_display": day.strftime("%d-%m-%Y"),
        "day_raw": day.strftime("%Y-%m-%d"),
        "unit": dept_filter,
    })


def resign_report(request):
    unit_filter = request.GET.get('unit', 'ALL')
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')

    resign = ResignDtls.objects.using('main').all()

    if unit_filter and unit_filter != 'ALL':
        resign = resign.filter(dept=unit_filter)

    # Compute current month bounds
    today = timezone.now().date()
    first_day_of_month = today.replace(day=1)

    # Default to this month if no dates provided
    if not from_date and not to_date:
        resign = resign.filter(resigndt__date__range=(first_day_of_month, today))
        effective_from = first_day_of_month
        effective_to = today
    else:
        if from_date and to_date:
            resign = resign.filter(resigndt__date__range=(from_date, to_date))
            effective_from = from_date
            effective_to = to_date
        elif from_date:
            resign = resign.filter(resigndt__date__gte=from_date)
            effective_from = from_date
            effective_to = None
        else:  # only to_date
            resign = resign.filter(resigndt__date__lte=to_date)
            effective_from = None
            effective_to = to_date

    resign = resign.order_by('-resigndt')

    for order in resign:
        if getattr(order, 'photo', None):
            filename = os.path.basename(order.photo)
            if settings.DEBUG:
                order.photo = f"http://app.herofashion.com/staff_images/{filename}"
        else:
            order.photo = None

    total_resignations = resign.count()

    avg_days = 0
    if total_resignations > 0:
        total_days = sum([r.days_worked for r in resign if getattr(r, 'days_worked', None)])
        avg_days = int(total_days / total_resignations) if total_days > 0 else 0

    # This month count (based on calendar month regardless of filters)
    this_month_count = ResignDtls.objects.using('main') \
        .filter(resigndt__date__gte=first_day_of_month, resigndt__date__lte=today) \
        .count()

    departments = ResignDtls.objects.using('main') \
        .values_list('dept', flat=True).distinct().order_by('dept')

    context = {
        'resign': resign,
        'departments': departments,
        'unit': unit_filter,
        'from_date': effective_from if not from_date and not to_date else from_date,
        'to_date': effective_to if not from_date and not to_date else to_date,
        'total_resignations': total_resignations,
        'avg_days': avg_days,
        'this_month_count': this_month_count,
    }

    return render(request, 'hr/regin.html', context)


def join_data(request):
    # Read GET params: ?unit=Stitching&start=2025-10-01&end=2025-10-15
    unit = request.GET.get('unit') or 'ALL'
    start_str = request.GET.get('start') or ''
    end_str = request.GET.get('end') or ''

    # 🗓️ Default to current month when no dates provided
    today = date.today()
    if not start_str and not end_str:
        first_day = today.replace(day=1)
        start_str = first_day.isoformat()
        end_str = today.isoformat()

    # Base queryset
    qs = Empjoin.objects.using('main').all()

    # Unit filter (ignore when ALL)
    if unit and unit != 'ALL':
        qs = qs.filter(dept=unit)

    # Inclusive date-only filters for DateTimeField joindt
    if start_str and end_str:
        qs = qs.filter(joindt__date__range=[start_str, end_str])
    elif start_str:
        qs = qs.filter(joindt__date__gte=start_str)
    elif end_str:
        qs = qs.filter(joindt__date__lte=end_str)

    # Optional photo URL normalization in DEBUG
    rows = []
    for rec in qs:
        if getattr(rec, 'photo', None):
            filename = os.path.basename(rec.photo)
            if getattr(settings, 'DEBUG', False):
                rec.photo = f"http://app.herofashion.com/staff_images/{filename}"
        else:
            rec.photo = None
        rows.append(rec)

    total_joins = qs.count()

    # Distinct departments for select
    departments = (
        Empjoin.objects.using('main')
        .values_list('dept', flat=True) 
        .distinct()
        .order_by('dept')
    )

    context = {
        'rows': rows,
        'unit': unit,
        'start': start_str,
        'end': end_str,
        'total_joins': total_joins,
        'departments': departments,
    }

    return render(request, 'hr/join.html', context)


EXCLUDED_DEPTS = [
    "Maintenance", 
    "Maintanence", 
    "Maintainence", 
    "Maintenanace", 
    "Maintaince",
    "Service"
]

def staff_report(request):
    from datetime import date

    unit = request.GET.get('dept', 'ALL')

    today = date.today()
    date_str = request.GET.get('date', today.isoformat())

    try:
        selected_date = date.fromisoformat(date_str)
    except:
        selected_date = today

    departments = (
        AttStaff.objects.using('demo')
        .exclude(dept__in=EXCLUDED_DEPTS)
        .values_list('dept', flat=True)
        .distinct()
        .order_by('dept')
    )

    queryset = (
        AttStaff.objects.using('demo')
        .filter(dt__date=selected_date)
        .exclude(dept__in=EXCLUDED_DEPTS)
    )

    if unit != 'ALL':
        queryset = queryset.filter(dept=unit)

    unit_data_agg = queryset.values('dept').annotate(
        total=Sum('onroll'),
        present=Sum('present'),
        absent=Sum('absent')
    ).order_by('dept')

    unit_data_list = []
    for item in unit_data_agg:
        total = item['total'] or 0
        present = item['present'] or 0
        absent = item['absent'] or 0

        unit_data_list.append({
            'unit': item['dept'],
            'total': total,
            'present': present,
            'absent': absent,
            'present_pct': round((present * 100 / total), 2) if total else 0,
            'absent_pct': round((absent * 100 / total), 2) if total else 0,
        })

    context = {
        'unit': unit,
        'selected_date': selected_date.strftime('%d-%m-%Y'),
        'selected_date_value': selected_date.isoformat(),
        'unit_data_list': unit_data_list,
        'departments': departments,
    }

    return render(request, 'hr/staff.html', context)

def staff_pre(request):
    try:
        date_str = request.GET.get('date')
        dept = request.GET.get('dept', 'ALL')

        # 1. Use the correct Model (StaffAtt) and Database ('demo1')
        staff = StaffAtt.objects.using('demo1').filter(intime__isnull=False)

        # 2. Date Filtering
        if date_str and date_str.strip() != 'undefined':
            try:
                sel_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                
                # --- FIX 1: Changed 'dt__date' to 'date__date' ---
                # The StaffAtt model uses 'date', not 'dt'
                staff = staff.filter(date__date=sel_date)
                
            except ValueError:
                print(f"Date format error: {date_str}")
                return JsonResponse({'error': 'Invalid date format'}, status=400)

        # 3. Dept Filtering
        if dept and dept != 'ALL':
            staff = staff.filter(dept=dept)

        # 4. Get Values
        # --- FIX 2: Changed 'code' to 'code_emb_attendance_fact' ---
        # The StaffAtt model does not have a 'code' field.
        staff = staff.values(
            'code_emb_attendance_fact', 
            'name',
            'dept',
            'img'
        ).distinct().order_by('name')

        data = []
        for emp in staff:
            photo_url = None
            if emp['img']:
                try:
                    # Fix: Safely handle image path
                    filename = os.path.basename(str(emp['img']))
                    photo_url = f"https://app.herofashion.com/staff_images/{filename}"
                except Exception:
                    photo_url = None

            data.append({
                # Map the database field to 'code' so the frontend works
                'code': emp['code_emb_attendance_fact'], 
                'name': emp['name'],
                'dept': emp['dept'],
                'img': photo_url
            })

        return JsonResponse(data, safe=False)

    except Exception as e:
        # Debugging: This prints the specific error to your terminal
        print(f"CRITICAL ERROR in staff_pre: {str(e)}")
        return JsonResponse({'error': str(e)}, status=500)



def staff_abe(request):
    try:
        # Get parameters from request
        date_str = request.GET.get('date')
        dept_param = request.GET.get('dept', 'ALL') 

        # 1. Use the 'demo' database
        staff_qs = StaffAbsent.objects.using('demo').all()

        # 2. Date Filtering (using 'dt' field from your model)
        if date_str and date_str != 'undefined':
            try:
                target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
                # Filter datetime field by date component
                staff_qs = staff_qs.filter(dt__date=target_date)
            except ValueError:
                return JsonResponse({'error': 'Invalid date format'}, status=400)

        # 3. Department Filtering (using 'wunit' field)
        if dept_param and dept_param != 'ALL':
            staff_qs = staff_qs.filter(wunit=dept_param)

        # 4. Select fields and order
        # We fetch 'wunit' but will rename it to 'dept' in the loop for the frontend
        staff_data = staff_qs.values('code', 'name', 'wunit', 'photo').order_by('name')

        data = []
        for emp in staff_data:
            # Handle Photo URL logic
            photo_url = None
            if emp['photo']:
               
                    filename = os.path.basename(str(emp['photo']))
                    photo_url = f"https://app.herofashion.com/staff_images/{filename}"
            else:
                photo_url = None

            data.append({
                'code': emp['code'],
                'name': emp['name'],
                'dept': emp['wunit'], # Mapping wunit -> dept for the JS to read
                'photo': photo_url
            })

        return JsonResponse(data, safe=False)

    except Exception as e:
        print(f"Error in staff_abe: {str(e)}")
        return JsonResponse({'error': str(e)}, status=500)
   
DEPT_NAME_MAP = {
    "HR": "HR",
    "Production": "Production",
    "Finance": "Finance",
    "Merchandising": "Merch",  # important!
}

# UI names used by charts
DEPT_LIST = ["HR", "Production", "Finance", "Merch"]

# Excluded departments
EXCLUDED_DEPTS = ["Security", "Drivers"]  # your original


def week_bounds_mon_sat():
    """Return Monday–Saturday of the current week."""
    today = date.today()
    dow = today.weekday()
    monday = today - timedelta(days=dow)
    saturday = monday + timedelta(days=5)
    return monday, saturday
    


EXCLUDED_DEPTS = [
    "Maintenance", 
    "Maintanence", 
    "Maintainence", 
    "Maintenanace", 
    "Maintaince",
    "Service"
]

def staff_overview(request):

    # ------------------------------------------
    # 1. Get filters
    # ------------------------------------------
    dept = request.GET.get("dept", "ALL")

    start_date_str = request.GET.get("startDate")
    end_date_str = request.GET.get("endDate")

    if start_date_str and end_date_str:
        try:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d").date()
            end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()
        except:
            start_date, end_date = week_bounds_mon_sat()
    else:
        start_date, end_date = week_bounds_mon_sat()

    today = date.today()
    iter_end = min(end_date, today)

    # ------------------------------------------
    # 2. Base Query
    # ------------------------------------------
    qs = (
        AttStaff.objects.using("demo")
        .annotate(date_only=TruncDate("dt"))
        .filter(date_only__range=[start_date, iter_end])
        .exclude(dept__in=EXCLUDED_DEPTS)
        .exclude(dept__iexact="All")
    )

    if dept and dept.upper() != "ALL":
        qs = qs.filter(dept=dept)

    # ------------------------------------------
    # 3. Dept-wise real values
    # ------------------------------------------
    agg = qs.values("date_only", "dept").annotate(
        total=Sum("onroll"),
        present=Sum("present"),
        absent=Sum("absent"),
        leave=Sum("leave"),

    )

    dept_map = {}

    for r in agg:
        d = r["date_only"]

        if d not in dept_map:
            dept_map[d] = {}

        db_name = r["dept"].strip()
        ui_name = DEPT_NAME_MAP.get(db_name, db_name)

        dept_map[d][ui_name] = {
            "total": r["total"] or 0,
            "present": r["present"] or 0,
            "absent": r["absent"] or 0,
            "leave": r["leave"] or 0
        }

    # ------------------------------------------
    # 4. Regular totals for table
    # ------------------------------------------
    agg_table = qs.values("date_only").annotate(
        total=Sum("onroll"),
        present=Sum("present"),
        absent=Sum("absent"),
        leave=Sum("leave"),
    )

    table_map = {r["date_only"]: r for r in agg_table}

    # ------------------------------------------
    # 5. Build JSON response array
    # ------------------------------------------
    response_data = []

    d = start_date
    while d <= iter_end:
        row = table_map.get(d, {"total": 0, "present": 0, "absent": 0})

        total = row["total"] or 0
        present = row["present"] or 0
        absent = row["absent"] or 0
        leave = row["leave"] or 0

        dept_struct = {}
        for dep in DEPT_LIST:
            dept_struct[dep] = dept_map.get(d, {}).get(
                dep,
                {"total": 0, "present": 0, "absent": 0 , "leave": 0},
            )

        response_data.append({
            "unit": dept,
            "date": d.strftime("%Y-%m-%d"),

            "total": total,
            "present": present,
            "present_pct": round((present / total) * 100, 1) if total else 0,
            "absent": absent,
            "absent_pct": round((absent / total) * 100, 1) if total else 0,

            "leave": leave,
            "leave_pct": round((leave / total) * 100, 1) if total else 0,

            "departments": dept_struct,
        })

        d += timedelta(days=1)

    # ------------------------------------------
    # 6. Department dropdown list
    # ------------------------------------------
    departments = (
        AttStaff.objects.using("demo")
        .exclude(dept__iexact="All")
        .exclude(dept__in=EXCLUDED_DEPTS)
        .values_list("dept", flat=True)
        .distinct()
        .order_by("dept")
    )

    # ------------------------------------------
    # 7. HOLIDAY DATA from Garmentrk DB
    # ------------------------------------------
    holidays_qs = Holiday.objects.using("main").all().values("dt", "descr")

    holidays_dict = {}
    for h in holidays_qs:
        d = h["dt"].strftime("%Y-%m-%d")
        holidays_dict[d] = h["descr"]

    # ------------------------------------------
    # 8. Render Template
    # ------------------------------------------
    context = {
        "data": response_data,
        "unit": dept,
        "departments": departments,
        "default_start": start_date.strftime("%Y-%m-%d"),
        "default_end": end_date.strftime("%Y-%m-%d"),

        # ★ ADD THIS TO TEMPLATE FOR JS ★
        "holidays": holidays_dict,
    }
    return render(request, "hr/staff_overview.html", context)


def _month_range(start, end):
    """Yield first day of each month between start and end (inclusive)."""
    cur = date(start.year, start.month, 1)
    last = date(end.year, end.month, 1)
    out = []
    while cur <= last:
        out.append(cur)
        # next month
        if cur.month == 12:
            cur = date(cur.year + 1, 1, 1)
        else:
            cur = date(cur.year, cur.month + 1, 1)
    return out

def _fill_months(counts_by_month, months):
    """Ensure every month key exists with 0."""
    return [counts_by_month.get(m, 0) for m in months]

def _to_js_ts(d):
    """Convert Python date to JavaScript timestamp (milliseconds since epoch)."""
    from datetime import datetime, timezone as dt_timezone  # ensure we use stdlib timezone
    dt = datetime(d.year, d.month, 1, tzinfo=dt_timezone.utc)
    return int(dt.timestamp() * 1000)

def _day_range(start, end):
    today = date.today()
    days = []
    cur = start
    while cur <= end and cur <= today:
        days.append(cur)
        cur += timedelta(days=1)
    return days

def _fill_days(counts_by_day, days):
    return [counts_by_day.get(d, 0) for d in days]

def _to_js_ts(d):
    if isinstance(d, (datetime, date)):
        dt = datetime(d.year, d.month, getattr(d, "day", 1), tzinfo=dt_timezone.utc)
        return int(dt.timestamp() * 1000)

    if isinstance(d, str):
        if not any(ch.isdigit() for ch in d):
            return None
        try:
            d = datetime.fromisoformat(d).date()
        except Exception:
            try:
                d = datetime.strptime(d.split(" ")[0], "%Y-%m-%d").date()
            except Exception:
                return None
        dt = datetime(d.year, d.month, d.day, tzinfo=dt_timezone.utc)
        return int(dt.timestamp() * 1000)

    return None


def workforce_trends(request):

    rng = (request.GET.get("range") or "1M").upper()
    dept = request.GET.get("dept", "ALL")

    # Date filter from inputs
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    today = date.today()

    # ---------------------------
    #  DATE FILTER LOGIC
    # ---------------------------
    if start_date and end_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
        except:
            start = today.replace(day=1)
            end = today
    else:
        # RANGE BUTTON LOGIC
        if rng == "1M":
            start = today.replace(day=1)
            end = today

        elif rng == "6M":
            start = today - relativedelta(months=6)
            end = today

        elif rng == "1Y":
            start = today - relativedelta(years=1)
            end = today

        elif rng == "MAX":
            first_join = Empjoin.objects.using("main").order_by("joindt").first()
            first_resign = ResignDtls.objects.using("main").order_by("resigndt").first()

            earliest = today
            if first_join: earliest = min(earliest, first_join.joindt.date())
            if first_resign: earliest = min(earliest, first_resign.resigndt.date())

            start = earliest
            end = today

        else:
            start = today.replace(day=1)
            end = today

    # Allowed categories
    cats = ["TAILOR", "CHECKING", "IRONING", "PACKING"]
    allowed_cats = set(cats)

    # MAIN FILTERS
    join_qs = Empjoin.objects.using("main").filter(category__in=allowed_cats)
    resign_qs = ResignDtls.objects.using("main").filter(category__in=allowed_cats)

    join_qs = join_qs.filter(joindt__date__range=[start, end])
    resign_qs = resign_qs.filter(resigndt__date__range=[start, end])

    if dept != "ALL":
        join_qs = join_qs.filter(dept=dept)
        resign_qs = resign_qs.filter(dept=dept)

    # DAILY DATA
    join_days = join_qs.annotate(d=TruncDay("joindt")).values("d").annotate(c=Count("id")).order_by("d")
    resign_days = resign_qs.annotate(d=TruncDay("resigndt")).values("d").annotate(c=Count("slno")).order_by("d")

    days = _day_range(start, end)
    counts_join = {i["d"].date(): i["c"] for i in join_days}
    counts_resign = {i["d"].date(): i["c"] for i in resign_days}

    join_series = _fill_days(counts_join, days)
    resign_series = _fill_days(counts_resign, days)

    x_ts = [_to_js_ts(d) for d in days]

    # CATEGORY TOTALS
    cat_join_vals = [0] * len(cats)
    cat_resign_vals = [0] * len(cats)
    cat_idx = {c: i for i, c in enumerate(cats)}

    for row in join_qs.values("category").annotate(c=Count("id")):
        cat = row["category"].upper()
        cat_join_vals[cat_idx[cat]] = row["c"]

    for row in resign_qs.values("category").annotate(c=Count("slno")):
        cat = row["category"].upper()
        cat_resign_vals[cat_idx[cat]] = row["c"]

    # CATEGORY DAILY TREND
    daily_join = defaultdict(lambda: defaultdict(int))
    daily_resign = defaultdict(lambda: defaultdict(int))

    for row in join_qs.annotate(d=TruncDay("joindt")).values("d", "category").annotate(c=Count("id")):
        d = row["d"].date()
        cat = row["category"].upper()
        daily_join[cat][d] = row["c"]

    for row in resign_qs.annotate(d=TruncDay("resigndt")).values("d", "category").annotate(c=Count("slno")):
        d = row["d"].date()
        cat = row["category"].upper()
        daily_resign[cat][d] = row["c"]

    day_labels = [_to_js_ts(d) for d in days]
    daily_join_series = []
    daily_resign_series = []

    for cat in cats:
        daily_join_series.append({
            "name": cat,
            "data": [daily_join[cat].get(d, 0) for d in days]
        })
        daily_resign_series.append({
            "name": cat,
            "data": [daily_resign[cat].get(d, 0) for d in days]
        })

    # CONTEXT
    context = {
        "x_ts": x_ts,
        "join_series": join_series,
        "resign_series": resign_series,
        "cats": cats,
        "cat_join_vals": cat_join_vals,
        "cat_resign_vals": cat_resign_vals,

        # daily category trend
        "day_labels": day_labels,
        "daily_join_series": daily_join_series,
        "daily_resign_series": daily_resign_series,

        # filters
        "filters": {
            "range": rng,
            "start_date": start.strftime("%Y-%m-%d"),
            "end_date": end.strftime("%Y-%m-%d")
        },
    }

    return render(request, "hr/jrs.html", context)

# make sure _day_range and _to_js_ts exist in this module (you already have them)

def workforce_unit_trends(request):
    """
    Unit-wise workforce trends page (same design as jrs.html, separate page).
    Shows:
      - Daily Joins vs Resigns (overall series)
      - Unit-wise Totals (bar)
      - Unit-wise Daily Trend (line per unit)
    """

    rng = (request.GET.get("range") or "1M").upper()
    unit_filter = request.GET.get("unit", "ALL")   # optional unit filter (not required)
    start_date = request.GET.get("start_date")
    end_date = request.GET.get("end_date")

    today = date.today()

    # date selection (manual beats range)
    if start_date and end_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
        except Exception:
            start = today.replace(day=1)
            end = today
    else:
        if rng == "1M":
            start = today.replace(day=1)
            end = today
        elif rng == "6M":
            start = today - relativedelta(months=6)
            end = today
        elif rng == "1Y":
            start = today - relativedelta(years=1)
            end = today
        elif rng == "MAX":
            # find earliest date across both sources
            first_join = Empjoin.objects.using("main").order_by("joindt").first()
            first_resign = ResignDtls.objects.using("main").order_by("resigndt").first()
            earliest = today
            if first_join: earliest = min(earliest, first_join.joindt.date())
            if first_resign: earliest = min(earliest, first_resign.resigndt.date())
            start = earliest
            end = today
        else:
            start = today.replace(day=1)
            end = today

    # Base querysets
    join_qs = Empjoin.objects.using("main").all()
    resign_qs = ResignDtls.objects.using("main").all()

    # Filter by date range
    join_qs = join_qs.filter(joindt__date__range=[start, end])
    resign_qs = resign_qs.filter(resigndt__date__range=[start, end])

    # Optional unit filter
    if unit_filter and unit_filter.upper() != "ALL":
        join_qs = join_qs.filter(dept=unit_filter)
        resign_qs = resign_qs.filter(dept=unit_filter)

    # Determine units (departments) present in these qs (union)
    units_from_joins = list(join_qs.values_list('dept', flat=True).distinct())
    units_from_resigns = list(resign_qs.values_list('dept', flat=True).distinct())
    units = sorted(list({(u or "Unknown").upper() for u in units_from_joins + units_from_resigns}))

    # DAILY totals (overall joins/resigns per day)
    join_days = join_qs.annotate(d=TruncDay("joindt")).values("d").annotate(c=Count("id")).order_by("d")
    resign_days = resign_qs.annotate(d=TruncDay("resigndt")).values("d").annotate(c=Count("slno")).order_by("d")

    counts_join = {i["d"].date(): i["c"] for i in join_days}
    counts_resign = {i["d"].date(): i["c"] for i in resign_days}

    days = _day_range(start, end)
    join_series = _fill_days(counts_join, days)
    resign_series = _fill_days(counts_resign, days)
    x_ts = [_to_js_ts(d) for d in days]

    # UNIT totals (joins & resigns)
    unit_join_vals = []
    unit_resign_vals = []
    # maintain order aligned with `units`
    join_totals_by_unit = {r['dept'].upper(): r['c'] for r in join_qs.values('dept').annotate(c=Count('id'))}
    resign_totals_by_unit = {r['dept'].upper(): r['c'] for r in resign_qs.values('dept').annotate(c=Count('slno'))}

    for u in units:
        unit_join_vals.append(join_totals_by_unit.get(u, 0))
        unit_resign_vals.append(resign_totals_by_unit.get(u, 0))

    # UNIT daily trend (one series per unit)
    unit_daily_join = defaultdict(lambda: defaultdict(int))
    unit_daily_resign = defaultdict(lambda: defaultdict(int))

    for row in join_qs.annotate(d=TruncDay("joindt")).values("d", "dept").annotate(c=Count("id")):
        d = row["d"].date()
        u = (row["dept"] or "Unknown").upper()
        unit_daily_join[u][d] = row["c"]

    for row in resign_qs.annotate(d=TruncDay("resigndt")).values("d", "dept").annotate(c=Count("slno")):
        d = row["d"].date()
        u = (row["dept"] or "Unknown").upper()
        unit_daily_resign[u][d] = row["c"]

    unit_daily_join_series = []
    unit_daily_resign_series = []

    for u in units:
        unit_daily_join_series.append({
            "name": u,
            "data": [unit_daily_join[u].get(d, 0) for d in days]
        })
        unit_daily_resign_series.append({
            "name": u,
            "data": [unit_daily_resign[u].get(d, 0) for d in days]
        })

    context = {
        # daily overall
        "x_ts": x_ts,
        "join_series": join_series,
        "resign_series": resign_series,

        # units & totals
        "units": units,
        "unit_join_vals": unit_join_vals,
        "unit_resign_vals": unit_resign_vals,

        # unit daily trend
        "day_labels": [_to_js_ts(d) for d in days],
        "unit_daily_join_series": unit_daily_join_series,
        "unit_daily_resign_series": unit_daily_resign_series,

        # filters
        "filters": {
            "range": rng,
            "start_date": start.strftime("%Y-%m-%d"),
            "end_date": end.strftime("%Y-%m-%d"),
            "unit": unit_filter
        },
        "ranges": ["1M","6M","1Y","MAX"],
    }

    return render(request, "hr/jrs_unit.html", context)


def home1 (request):
    return render(request, 'hr/home_1.html')




# Production Entry
def report(request):
    datas = VueOverall1.objects.using('demo1').all()
    job_datas = datas.values_list('jobno', flat=True).distinct().order_by('jobno')
    merch_datas = datas.values_list('o_merch', flat=True).distinct().order_by('o_merch')

    # print(" Job Datas:", job_datas)

    search = request.GET.get('search', '')
    unit = request.GET.get('unit', '')
    jobno = request.GET.get('jobno', '')
    merch = request.GET.get('merch', '')

    if search:
        datas = datas.filter(jobno__icontains=search) | datas.filter(o_merch__icontains=search) | datas.filter(clr__icontains=search)

    if unit and unit != "ALL":
        datas = datas.filter(unit=unit)

    if jobno:
        datas = datas.filter(jobno=jobno)

    if merch:
        datas = datas.filter(o_merch=merch)

    data_count = datas.count()


    for order in datas:
        if order.Image:
            filename = os.path.basename(order.Image)
            order.Image = f"https://app.herofashion.com/pro_image/{filename}"
        else:
            order.Image = None
  

    return render(request, 'stock.html', {
        'datas': datas,
        'data_count': data_count,
        'job_datas': job_datas,
        'merch_datas': merch_datas,
    })


#Finance Reprot Views

def bill(request):
    qs = BillAge.objects.using('demo1')

    # ---------------- FILTERS ----------------
    supplier = request.GET.get('supplier')
    module = request.GET.get('module')
    employee = request.GET.get('employees')
    company = request.GET.get('company')
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')

    if supplier and supplier != "ALL":
        qs = qs.filter(suppliers=supplier)

    if module and module != "ALL":
        qs = qs.filter(module=module)

    if employee and employee != "ALL":
        qs = qs.filter(employees=employee)

    if company and company != "ALL":
        qs = qs.filter(company=company)

    if from_date:
        qs = qs.filter(billdate__date__gte=from_date)

    if to_date:
        qs = qs.filter(billdate__date__lte=to_date)

    # ---------------- AGING (DB SIDE) ----------------
    qs = qs.annotate(
        aging=ExpressionWrapper(
            Cast(F('edate'), IntegerField()) -
            Cast(F('billdate'), IntegerField()),
            output_field=IntegerField()
        )
    )

    # ---------------- SORTING ----------------
    qs = qs.order_by('module', '-aging')

    # ⚠️ SAFETY LIMIT (remove only if data < 50k)
    

    # ---------------- SERIALIZE ----------------
    data = []
    for idx, item in enumerate(qs, start=1):
        data.append({
            "no": idx,
            "supplier": item.suppliers,
            "company": item.company,
            "module": item.module,
            "employee": item.employees,
            "billdate": item.billdate,
            "edate": item.edate,
            "aging": item.aging,
            "amount": item.amount,
        })

    return JsonResponse({
        "count": len(data),
        "results": data
    }, safe=False)

def bill_page(request):
    from .models import BillAge

    qs = BillAge.objects.using('demo1')

    module_datas = qs.values_list('module', flat=True).distinct().order_by('module')
    suppliers = qs.values_list('suppliers', flat=True).distinct().order_by('suppliers')
    companies = qs.values_list('company', flat=True).distinct().order_by('company')
    employees_raw = qs.values_list('employees', flat=True).distinct().order_by('employees')

    employees = [{'id': i+1, 'name': n} for i, n in enumerate([e for e in employees_raw if e])]

    return render(request, 'Finance/bill.html', {
        'module_datas': module_datas,
        'suppliers': suppliers,
        'companies': companies,
        'employees': employees,
    })

def pass_view(request):
    # Fetch distinct values for the dropdowns
    # FIXED: Using 'module' instead of 'module1'
    module_data = BillPass.objects.using('demo1').values_list('module', flat=True).distinct()
    
    # Fetch Employees (handling dictionary return)
    employees = BillPass.objects.using('demo1').values('employees').distinct()
    
    # Fetch Suppliers
    suppliers = BillPass.objects.using('demo1').values_list('suppliers', flat=True).distinct()

    context = {
        'module_data': module_data,
        'employees': employees,
        'suppliers': suppliers,
    }
    return render(request, 'Finance/pass.html', context)

# --- 2. API View (Handles AJAX Data) ---
def pass_data_api(request):
    qs = BillPass.objects.using('demo1').all()

    # --- BASIC FILTERS ---
    module_param = request.GET.get('module')
    if module_param:
        qs = qs.filter(module=module_param)

    emp = request.GET.get('employees')
    if emp and emp != 'ALL':
        qs = qs.filter(employees=emp)

    supplier = request.GET.get('supplier')
    if supplier and supplier != 'ALL':
        qs = qs.filter(suppliers=supplier)

    status = request.GET.get('payment_status')
    if status and status != 'ALL':
        qs = qs.filter(paymentstatus__iexact=status)

    # --------------------------------------------------
    # ✅ BILL DATE RANGE FILTER
    # --------------------------------------------------
    bill_from = request.GET.get('bill_from')
    bill_to = request.GET.get('bill_to')

    if bill_from and bill_to:
        qs = qs.filter(billdate__range=[bill_from, bill_to])
    elif bill_from:
        qs = qs.filter(billdate__gte=bill_from)
    elif bill_to:
        qs = qs.filter(billdate__lte=bill_to)

    # --------------------------------------------------
    # ✅ PAYMENT DATE RANGE FILTER (NEW)
    # --------------------------------------------------
    pay_from = request.GET.get('pay_from')
    pay_to = request.GET.get('pay_to')

    if pay_from and pay_to:
        qs = qs.filter(paymentdate__range=[pay_from, pay_to])
    elif pay_from:
        qs = qs.filter(paymentdate__gte=pay_from)
    elif pay_to:
        qs = qs.filter(paymentdate__lte=pay_to)

    # --- AGING ---
    qs = qs.annotate(
        calculated_aging=Coalesce(
            F('paymentdate'),
            Cast(Now(), DateField())
        ) - F('billdate')
    )

    # --- STATS ---
    stats = qs.aggregate(
        normal=Count('no', filter=Q(calculated_aging__lte=timedelta(days=30))),
        risk=Count('no', filter=Q(calculated_aging__gt=timedelta(days=30), calculated_aging__lte=timedelta(days=45))),
        high_risk=Count('no', filter=Q(calculated_aging__gt=timedelta(days=45))),
        total_amount=Sum('amount')
    )

    qs = qs.order_by('-calculated_aging', 'module')

    paginator = Paginator(qs, 500)
    page_obj = paginator.get_page(request.GET.get('page', 1))

    results = []
    for x in page_obj:
        results.append({
            "id": x.no,
            "billdate": x.billdate.isoformat() if x.billdate else None,
            "paymentdate": x.paymentdate.isoformat() if x.paymentdate else None,
            "calculated_aging": x.calculated_aging.days if x.calculated_aging else 0,
            "paymentstatus": x.paymentstatus,
            "module": x.module,
            "suppliers": x.suppliers,
            "employees": x.employees,
            "user_name": "Admin",
            "billno": x.billno,
            "amount": x.amount
        })

    return JsonResponse({
        "results": results,
        "page": page_obj.number,
        "total_pages": paginator.num_pages,
        "total_count": paginator.count,
        "start_index": page_obj.start_index(),
        "end_index": page_obj.end_index(),
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous(),
        "stats": {
            "normal": stats['normal'] or 0,
            "risk": stats['risk'] or 0,
            "high_risk": stats['high_risk'] or 0,
            "total_amount": stats['total_amount'] or 0
        }
    })


def approval(request):
    # Fetch distinct values for dropdowns efficiently
    qs = BillMdapprove.objects.using('demo1')
    
    # Get distinct Incharges, filter out None/Empty, and sort
    incharge_list = sorted([x for x in qs.values_list('lz_incharge', flat=True).distinct() if x])
    
    context = {
        'module_data': sorted([x for x in qs.values_list('lz_module_name1', flat=True).distinct() if x]),
        'suppliers': sorted([x for x in qs.values_list('supplier', flat=True).distinct() if x]),
        'employees': [{'id': name, 'name': name} for name in incharge_list], # Passed name as ID for easier API filtering
    }
    return render(request, 'Finance/approval.html', context)


# --- 2. API View (Handles Data & Filters) ---
def approval_api(request):
    qs = BillMdapprove.objects.using('demo1').all()

    # --- Filters ---
    module = request.GET.get('module')
    supplier = request.GET.get('supplier')
    incharge = request.GET.get('employees') # Receiving Name directly
    md_status = request.GET.get('mdapproval')
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')

    if module and module != "ALL":
        qs = qs.filter(lz_module_name1=module) # Note: Checked field name from your code
    
    if supplier and supplier != "ALL":
        qs = qs.filter(lz_supplier=supplier)
        
    if incharge and incharge != "ALL":
        qs = qs.filter(lz_incharge=incharge)

    # --- MD Approval Mapping (Database Level) ---
    md_map_yes = ["1", "yes", "y", "Approved", "approved", "approved by md"]
    md_map_no = ["0", "no", "n", "Not approved", "not approved", "rejected"]

    if md_status:
        if md_status.lower() == "yes":
            qs = qs.filter(mdapproval__in=md_map_yes)
        elif md_status.lower() == "no":
            qs = qs.filter(mdapproval__in=md_map_no)

    # --- Date Filter ---
    if from_date:
        qs = qs.filter(billdate__date__gte=from_date)
    if to_date:
        qs = qs.filter(billdate__date__lte=to_date)

    # --- Sorting ---
    # Incharge ASC -> Bill Date DESC -> E-Date ASC
    qs = qs.order_by('lz_incharge', '-billdate', 'edate')

    # --- Pagination ---
    paginator = Paginator(qs, 500) # 500 records per page
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)

    # --- Serialization ---
    results = []
    start_idx = page_obj.start_index()

    for idx, item in enumerate(page_obj, start=start_idx):
        # Normalize MD Status
        raw_md = (item.mdapproval or "").lower().strip()
        md_norm = "Yes" if raw_md in md_map_yes else ("No" if raw_md in md_map_no else "-")

        results.append({
            "no": idx,
            "billdate": item.billdate,
            "edate": item.edate,
            "module": item.lz_module_name1,
            "supplier": item.supplier, # Display name
            "supplier": item.supplier, # Filter name
            "username": item.username,
            "incharge": item.lz_incharge,
            "company": item.company_name,
            "billno": item.billno1,
            "md_status": md_norm,
            "amount": item.ra_billvalue
        })

    return JsonResponse({
        "results": results,
        "total_records": paginator.count,
        "page": page_obj.number,
        "num_pages": paginator.num_pages,
        "has_next": page_obj.has_next(),
        "has_previous": page_obj.has_previous()
    })


# Adjust import based on your app structure
# from .models import BillAge 

def dashboard(request):
    # Ensure exact names match your DB
    target_employees = ['Vijaya Kumar', 'Accessory', 'Senthil', 'Ganesh']

    qs = BillAge.objects.using('demo1').filter(
        employees__in=target_employees
    )

    # ---------------- DATE FILTERS ----------------
    # (Simplified logic since presets are removed from UI, defaulting to custom or all)
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')

    if from_date and to_date:
        qs = qs.filter(
            Q(billdate__date__range=[from_date, to_date]) |
            Q(edate__date__range=[from_date, to_date])
        )
    # ------------------------------------------------

    # GROUPING LOGIC: Combine Ganesh & Vijaya Kumar
    # We annotate a new field 'display_name'. 
    # If employee is Ganesh or Vijaya Kumar, it becomes 'Ganesh & Vijaya Kumar'.
    # Otherwise, it stays as the original employee name.
    
    qs = qs.annotate(
        display_name=Case(
            When(employees__in=['Ganesh', 'Vijaya Kumar'], then=Value('Ganesh & Vijaya Kumar')),
            default=F('employees'),
            output_field=CharField(),
        )
    )

    entry = (
        qs.values('display_name', 'module') # Group by the new display_name
        .annotate(
            total_bills=Count('no'),
            less_3=Count(Case(When(ageing__lt=3, then=1), output_field=IntegerField())),
            eq_3=Count(Case(When(ageing=3, then=1), output_field=IntegerField())),
            more_3=Count(Case(When(ageing__gt=3, then=1), output_field=IntegerField())),
        )
        .order_by('display_name', 'module')
    )

    context = {
        'entry': entry,
        'from_date': from_date,
        'to_date': to_date,
    }

    return render(request, 'finance/dashboard.html', context)


def bill_details(request):
    employee = request.GET.get('employee')
    module = request.GET.get('module')
    bucket = request.GET.get('bucket')
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')
    search_query = request.GET.get('search') # Get search term

    bills = BillAge.objects.using('demo1').all()

    # --- 1. Handle Employee Filter (Combined Logic) ---
    if employee:
        if employee == 'Ganesh & Vijaya Kumar':
            # specific logic to fetch both when the combined card is clicked
            bills = bills.filter(employees__in=['Ganesh', 'Vijaya Kumar'])
        else:
            bills = bills.filter(employees__iexact=employee.strip())

    if module and module.lower() != 'none':
        bills = bills.filter(module__iexact=module.strip())

    # --- 2. Date Filter ---
    if from_date and to_date:
        bills = bills.filter(
            Q(billdate__date__range=[from_date, to_date]) |
            Q(edate__date__range=[from_date, to_date])
        )

    # --- 3. Bucket Filter ---
    if bucket == 'less_3':
        bills = bills.filter(ageing__lt=3)
    elif bucket == 'eq_3':
        bills = bills.filter(ageing=3)
    elif bucket == 'more_3':
        bills = bills.filter(ageing__gt=3)

    # --- 4. GLOBAL SEARCH (Supplier & Bill No) ---
    if search_query:
        bills = bills.filter(
            Q(suppliers__icontains=search_query) | 
            Q(billno__icontains=search_query)
        )

    bills = bills.order_by('-ageing', '-billdate')

    return render(request, 'finance/bill_details.html', {'bills': bills})


def pay_dashboard(request):
    """
    Summary Dashboard View:
    - Target Employees: Vijaya Kumar, Accessory, Senthil, Ganesh
    - Groups 'Ganesh' & 'Vijaya Kumar' together.
    - Calculates counts based on PAYMENT DATE existence (not text status).
    - Splits into Normal (<30), Risk (30-45), High Risk (>45).
    """
    target_employees = ['Vijaya Kumar', 'Accessory', 'Senthil', 'Ganesh']

    # 1. Base Query
    qs = BillPass.objects.using('demo1').filter(
        employees__in=target_employees
    )

    # 2. Date Range Filter
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')

    if from_date and to_date:
        qs = qs.filter(
            Q(billdate__date__range=[from_date, to_date]) |
            Q(edate__date__range=[from_date, to_date])
        )

    # 3. Calculate Date Thresholds
    today = timezone.now().date()
    date_30_days_ago = today - timedelta(days=30)
    date_45_days_ago = today - timedelta(days=45)

    # 4. Grouping Logic
    qs = qs.annotate(
        display_name=Case(
            When(employees__in=['Ganesh', 'Vijaya Kumar'], then=Value('Ganesh & Vijaya Kumar')),
            default=F('employees'),
            output_field=CharField(),
        )
    )

    # 5. Aggregation
    entry = (
        qs.values('display_name', 'module')
        .annotate(
            total_bills=Count('no'),
            
            # --- PAID LOGIC (Has Payment Date) ---
            paid_count=Count(Case(When(paymentdate__isnull=False, then=1), output_field=IntegerField())),
            
            # Paid Aging
            paid_lt_30=Count(Case(When(paymentdate__isnull=False, billdate__gte=date_30_days_ago, then=1), output_field=IntegerField())),
            paid_30_45=Count(Case(When(paymentdate__isnull=False, billdate__lt=date_30_days_ago, billdate__gte=date_45_days_ago, then=1), output_field=IntegerField())),
            paid_gt_45=Count(Case(When(paymentdate__isnull=False, billdate__lt=date_45_days_ago, then=1), output_field=IntegerField())),

            # --- UNPAID LOGIC (No Payment Date) ---
            unpaid_count=Count(Case(When(paymentdate__isnull=True, then=1), output_field=IntegerField())),
            
            # Unpaid Aging
            unpaid_lt_30=Count(Case(When(paymentdate__isnull=True, billdate__gte=date_30_days_ago, then=1), output_field=IntegerField())),
            unpaid_30_45=Count(Case(When(paymentdate__isnull=True, billdate__lt=date_30_days_ago, billdate__gte=date_45_days_ago, then=1), output_field=IntegerField())),
            unpaid_gt_45=Count(Case(When(paymentdate__isnull=True, billdate__lt=date_45_days_ago, then=1), output_field=IntegerField())),
        )
        .order_by('display_name', 'module')
    )

    context = {
        'entry': entry,
        'from_date': from_date,
        'to_date': to_date,
    }

    return render(request, 'finance/pay_dash.html', context)


def pay_bill_details(request):
    """
    AJAX Modal View:
    - Filters bills based on specific criteria clicked in dashboard.
    - FIX: Handles 'None' module correctly.
    - FIX: Filters aging buckets based on billdate vs today.
    """
    # Fetch Parameters
    employee = request.GET.get('employee')
    module = request.GET.get('module')
    status = request.GET.get('status') # 'paid' or 'unpaid'
    aging = request.GET.get('aging')   # 'lt30', '30to45', 'gt45'
    
    from_date = request.GET.get('from_date')
    to_date = request.GET.get('to_date')
    search_query = request.GET.get('search')

    bills = BillPass.objects.using('demo1').all()
    
    # Date Thresholds
    today = timezone.now().date()
    date_30_days_ago = today - timedelta(days=30)
    date_45_days_ago = today - timedelta(days=45)

    # 1. Employee Filter
    if employee:
        if employee == 'Ganesh & Vijaya Kumar':
            bills = bills.filter(employees__in=['Ganesh', 'Vijaya Kumar'])
        else:
            bills = bills.filter(employees__iexact=employee.strip())

    # 2. Module Filter (FIXED)
    if module:
        clean_module = module.strip()
        if clean_module.lower() == 'none' or clean_module == '':
            # Look for NULL, Empty String, or actual 'None' text
            bills = bills.filter(
                Q(module__isnull=True) | 
                Q(module__exact='') | 
                Q(module__iexact='None')
            )
        else:
            bills = bills.filter(module__iexact=clean_module)

    # 3. Date Range Filter
    if from_date and to_date:
        bills = bills.filter(
            Q(billdate__date__range=[from_date, to_date]) |
            Q(edate__date__range=[from_date, to_date])
        )

    # 4. Status Filter (Based on Payment Date)
    if status == 'paid':
        bills = bills.filter(paymentdate__isnull=False)
    elif status == 'unpaid':
        bills = bills.filter(paymentdate__isnull=True)

    # 5. Aging Filter
    if aging == 'lt30':
        # Normal (< 30 days old) -> Bill Date is Recent
        bills = bills.filter(billdate__gte=date_30_days_ago)
    elif aging == '30to45':
        # Risk (30-45 days old)
        bills = bills.filter(billdate__lt=date_30_days_ago, billdate__gte=date_45_days_ago)
    elif aging == 'gt45':
        # High Risk (> 45 days old) -> Bill Date is Old
        bills = bills.filter(billdate__lt=date_45_days_ago)

    # 6. Global Search
    if search_query:
        bills = bills.filter(
            Q(suppliers__icontains=search_query) | 
            Q(billno__icontains=search_query) |
            Q(billno1__icontains=search_query)
        )

    # Order by date descending
    bills = bills.order_by('-billdate')

    return render(request, 'finance/pay_details.html', {'bills': bills})


def home2(request):
    return render(request, 'finance/home2.html')

