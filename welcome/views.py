from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .models import UserPermission,VueQc,Txorderdetstyles,AgGrid_table_Permission,VueOverall1,OrdOrderOms,Memployees,EmpAttendanceFact,OrdMaterialplanPen,OrdStk,FabFabricStatus,GeneralDeliveryReport,FabYarn,YarnPovspi,PrintNew,AllotPen1,OrdSampleStatus1,OrdUdfCompleteK,OrdUdf,Txorderdetstyles,Txorddetstylzudfs,Mbuyers,Msuppliers,OCompany,AccPlanPoPiPlusMinus,AccImage,KnittingStatus,FabKnitProgramPendingK
from .models import UserPermission,VueAdGrid1,VueAdGrid2,VueOverall1,AllotPen,OrdOrderOms,Memployees,EmpAttendanceFact,OrdMaterialplanPen,OrdStk,FabFabricStatus,GeneralDeliveryReport,FabYarn,YarnPovspi,PrintNew,AllotPen1,OrdSampleStatus1,OrdUdfCompleteK,PrintRgbAlt,Inward
from .models import OrdUdf,Txorderdetstyles,Corarlck,CoraRollcheck,Coraemp,Omsbalancediff,Paymentdt,YarnPurchaseStatus,YarnProcess,VueYarnStock,FabKnitYarnSummary,AccPoVsPi,AccessoryInwardPending,TBuyer,TOrder, Corarlck1
from .forms import OrdUdfForm
from datetime import datetime
import json
import pandas as pd
import numpy as np
from django.http import HttpResponse
from django.http import JsonResponse
from urllib.parse import quote
from django.views.decorators.clickjacking import xframe_options_exempt
from django.forms.models import model_to_dict

@login_required
def welcome(request):
    return render(request, 'welcome.html')


def user_list (request):
    users = User.objects.all()
    return render(request, 'welcome/user_list.html', {'users': users})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        print("Authenticated User:", user)
        if user is not None:
            login(request, user)
            return redirect('welcome')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'welcome/login.html')


import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login



@csrf_exempt
def save_grid_state(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_id = data.get("user_id")
        grid_name = data.get("grid_name")
        grid_key = data.get("grid_key")
        grid_history = data.get("grid_history") or datetime.now().isoformat()
        column_state = data.get("column_state")

        try:
            obj, created = AgGrid_table_Permission.objects.update_or_create(
                user_id=user_id,
                grid_name=grid_name,
                grid_key=grid_key,
                defaults={'column_state': column_state, 'grid_history': grid_history}
            )
            return JsonResponse({"success": True})
        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid method"}, status=405)





def load_grid_state(request):
    user_id = request.GET.get("user_id")
    grid_name = request.GET.get("grid_name")
    grid_key = request.GET.get("grid_key")  # <-- new

    try:
        qs = AgGrid_table_Permission.objects.filter(
            user_id=user_id,
            grid_name=grid_name
        )

        if grid_key:
            qs = qs.filter(grid_key=grid_key)

        grid_state = qs.order_by("-id").first()

        if not grid_state:
            return JsonResponse({"success": False, "column_state": {}})

        column_state = grid_state.column_state

        if isinstance(column_state, str):
            column_state = json.loads(column_state)

        return JsonResponse({
            "success": True,
            "column_state": column_state,
            "grid_key": grid_state.grid_key
        })

    except Exception as e:
        return JsonResponse({"success": False, "error": str(e)})

def list_grid_keys(request):
    user_id = request.GET.get("user_id")
    grid_name = request.GET.get("grid_name")

    layouts = AgGrid_table_Permission.objects.filter(
        user_id=user_id,
        grid_name=grid_name
    ).values("grid_key")

    return JsonResponse({
        "success": True,
        "keys": list(layouts)
    })

def get_grid_data(request):
    if request.method == 'POST':
        # Logic to fetch grid data goes here
        data = { 'total_count': 100, 'rows': [] }  # Example data
        return JsonResponse(data)
    return JsonResponse({'error': 'Invalid request'}, status=400)




@csrf_exempt  # Disable CSRF for API usage – only do this if you're not using session authentication from browsers
def login_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)  # Parse JSON payload
            username = data.get('username')
            password = data.get('password')

            if not username or not password:
                return JsonResponse({'error': 'Username and password are required.'}, status=400)

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                return JsonResponse({'message': 'Login successful', 'username': user.username}, status=200)
            else:
                return JsonResponse({'error': 'Invalid username or password.'}, status=401)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON.'}, status=400)

    return JsonResponse({'error': 'Only POST method is allowed.'}, status=405)

def logout_view(request):
    logout(request)
    return redirect('login')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken.')
        else:
            User.objects.create_user(username=username, password=password)
            messages.success(request, 'Account created successfully.')
            return redirect('login')
    return render(request, 'welcome/register.html')

@user_passes_test(lambda u: u.is_superuser)
def user_list(request):
    users = User.objects.all()

    if request.method == 'POST':
        for user in users:
            perm, created = UserPermission.objects.get_or_create(user=user)
            perm.can_access_admin = bool(request.POST.get(f'admin_{user.id}', False))
            perm.apps = bool(request.POST.get(f'apps_{user.id}', False))
            perm.production = bool(request.POST.get(f'production_{user.id}', False))
            perm.hr = bool(request.POST.get(f'hr_{user.id}', False))
            perm.mdsir = bool(request.POST.get(f'mdsir_{user.id}', False))
            perm.merch = bool(request.POST.get(f'merch_{user.id}', False))
            perm.cmt = bool(request.POST.get(f'cmt_{user.id}', False))
            perm.ie = bool(request.POST.get(f'ie_{user.id}', False))
            perm.fabric = bool(request.POST.get(f'fabric_{user.id}', False))
            perm.finance = bool(request.POST.get(f'finance_{user.id}', False))
            perm.cutting = bool(request.POST.get(f'cutting_{user.id}', False))
            perm.unit = bool(request.POST.get(f'unit_{user.id}', False))
            perm.save()
        messages.success(request, "Permissions updated successfully.")
        return redirect('user_list')

    
    permissions = {u.id: UserPermission.objects.get_or_create(user=u)[0] for u in users}

    return render(request, 'welcome/user_list.html', {'users': users, 'permissions': permissions})



def apk_download(request):
    return render(request, 'powerbi/apk_download.html')

def order(request):
    return render(request, 'powerbi/order.html')

@xframe_options_exempt
def server13(request):
    return render(request, 'powerbi/server13.html')

@xframe_options_exempt
def bala_employee(request):
    return render(request, 'balamurugan/employee1.html')

@xframe_options_exempt
def iframe_report(request):
    return render(request, 'powerbi/bala_iframe.html')

@xframe_options_exempt
def iframe_report1(request):
    return render(request, 'powerbi/bala_iframe1.html')

@xframe_options_exempt
def iframe_report2(request):
    return render(request, 'powerbi/iframe151.html')

@xframe_options_exempt
def iframe_report3(request):
    return render(request, 'powerbi/iframe3.html')

@xframe_options_exempt
def iframe_report4(request):
    return render(request, 'powerbi/iframe4.html')
@xframe_options_exempt
def iframe_report5(request):
    return render(request, 'powerbi/iframe5.html')
@xframe_options_exempt
def iframe_report6(request):
    return render(request, 'powerbi/iframe6.html')
@xframe_options_exempt
def iframe_report7(request):
    return render(request, 'powerbi/iframe7.html')
@xframe_options_exempt
def iframe_report8(request):
    return render(request, 'powerbi/iframe8.html')
@xframe_options_exempt
def iframe_report9(request):
    return render(request, 'powerbi/iframe9.html')
@xframe_options_exempt
def iframe_report10(request):
    return render(request, 'powerbi/iframe10.html')
@xframe_options_exempt
def iframe_report11(request):
    return render(request, 'powerbi/iframe11.html')

@xframe_options_exempt
def iframe_report12(request):
    return render(request, 'powerbi/iframe12.html')

@xframe_options_exempt
def otapp1(request):
    return render(request, 'powerbi/otapp1.html')


@xframe_options_exempt
def system1(request):
    return render(request, 'powerbi/system1.html')
@xframe_options_exempt
def system2(request):
    return render(request, 'powerbi/system2.html')

@xframe_options_exempt
def vslocal1(request):
    return render(request, 'powerbi/vslocal1.html')
@xframe_options_exempt
def vslocal2(request):
    return render(request, 'powerbi/vslocal2.html')


# @xframe_options_exempt
# def blocal1(request):
#     return render(request, 'powerbi/blocal1.html')


#Gate inward - react
@xframe_options_exempt
def gateinward(request):
    return render(request, 'GateInward/index.html')


@xframe_options_exempt
def blocal1(request):
    return render(request, 'balamurugan/blocal1.html')

@xframe_options_exempt
def blocal2(request):
    return render(request, 'balamurugan/blocal2.html')

@xframe_options_exempt
def blocal3(request):
    return render(request, 'balamurugan/blocal3.html')

@xframe_options_exempt
def blocal4(request):
    return render(request, 'balamurugan/blocal4.html')

@xframe_options_exempt
def blocal5(request):
    return render(request, 'balamurugan/blocal5.html')
@xframe_options_exempt
def blocal6(request):
    return render(request, 'balamurugan/blocal6.html')
@xframe_options_exempt
def blocal7(request):
    return render(request, 'balamurugan/blocal7.html')

@xframe_options_exempt
def blocal8(request):
    return render(request, 'balamurugan/blocal8.html')

@xframe_options_exempt
def blocal9(request):
    return render(request, 'balamurugan/blocal9.html')

@xframe_options_exempt
def blocal10(request):
    return render(request, 'balamurugan/blocal10.html')

@xframe_options_exempt
def blocal11(request):
    return render(request, 'balamurugan/blocal11.html')

@xframe_options_exempt
def blocal12(request):
    return render(request, 'balamurugan/blocal12.html')

@xframe_options_exempt
def blocal13(request):
    return render(request, 'balamurugan/blocal13.html')

@xframe_options_exempt
def blocal14(request):
    return render(request, 'balamurugan/blocal14.html')

# @xframe_options_exempt
# def blocal14(request):
#     return render(request, 'balamurugan/blocal14.html')

@xframe_options_exempt
def blocal15(request):
    return render(request, 'balamurugan/blocal15.html')

@xframe_options_exempt
def nlocal1(request):
    return render(request, 'Nandha/nlocal1.html')

@xframe_options_exempt
def nlocal2(request):
    return render(request, 'Nandha/nlocal2.html')

@xframe_options_exempt
def nlocal3(request):
    return render(request, 'Nandha/nlocal3.html')

@xframe_options_exempt
def nlocal4(request):
    return render(request, 'Nandha/nlocal4.html')


@xframe_options_exempt
def inout(request):
    return render(request, 'Nandha/inout.html')


@xframe_options_exempt
def iframe_1(request):
    return render(request, 'powerbi/iframe_1.html')

@xframe_options_exempt
def iframe_2(request):
    return render(request, 'powerbi/iframe_2.html')

@xframe_options_exempt
def iframe_3(request):
    return render(request, 'powerbi/iframe_3.html')

@xframe_options_exempt
def iframe_4(request):
    return render(request, 'powerbi/iframe_4.html')
@xframe_options_exempt
def iframe_5(request):
    return render(request, 'powerbi/iframe_5.html')
@xframe_options_exempt
def iframe_6(request):
    return render(request, 'powerbi/iframe_6.html')



@xframe_options_exempt
def server111(request):
    return render(request, 'powerbi/server111.html')
@xframe_options_exempt
def server112(request):
    return render(request, 'powerbi/server112.html')
@xframe_options_exempt
def server113(request):
    return render(request, 'powerbi/server113.html')
@xframe_options_exempt
def server114(request):
    return render(request, 'powerbi/server114.html')
@xframe_options_exempt
def server115(request):
    return render(request, 'powerbi/server115.html')
@xframe_options_exempt
def server116(request):
    return render(request, 'powerbi/server116.html')


@xframe_options_exempt
def server117(request):
    return render(request, 'powerbi/server117.html')

def order_ag_group(request):
    return render(request, 'powerbi/order_ag_group.html')

def emp_report_data(request):
    return render(request, 'powerbi/emp_report_data.html')


@xframe_options_exempt
def dlocal1(request):
    return render(request, 'powerbi/dlocal1.html')

@xframe_options_exempt
def dlocal2(request):
    return render(request, 'powerbi/dlocal2.html')

@xframe_options_exempt
def dlocal3(request):
    return render(request, 'powerbi/dlocal3.html')


@xframe_options_exempt
def server10(request):
    return render(request, 'powerbi/karthi10.html')

def fab_table(request):
    return render(request, 'powerbi/fab.html')

def grid_table(request):
    return render(request, 'powerbi/grid_table.html')

def orderst(request):
    return render(request, 'powerbi/orderst.html')

def order_u1(request):
    return render(request, 'powerbi/order_u1.html')

def empatt(request):
    return render(request, 'powerbi/empatt.html')

def fabmatpen1(request):
    return render(request, 'powerbi/Fabmatpen.html')

def sample_data(request):
    return render(request, 'powerbi/sample_data.html')




@xframe_options_exempt
def server171(request):
    return render(request, 'powerbi/server171.html')

@xframe_options_exempt
def website(request):
    return render(request, 'powerbi/website.html')

@xframe_options_exempt
def server172(request):
    return render(request, 'powerbi/server172.html')

@xframe_options_exempt
def server173(request):
    return render(request, 'powerbi/server173.html')

@xframe_options_exempt
def server174(request):
    return render(request, 'powerbi/server174.html')


# def Allot(request):
#     return render(request, 'powerbi/Allotpen.html')

def youtube(request):
    datas = VueOverall1.objects.using('demo1').values()

    # Modify image paths
    for obj in datas:
        raw_path = obj['Image'] if obj.get('Image') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['Image'] = f"https://app.herofashion.com/pro_image/{filename}"
        else:
            obj['Image'] = ""
    return render(request, 'powerbi/youtube.html', {'datas': datas})

def machineu(request):
    datas = VueOverall1.objects.using('demo1').values()
    # Modify image paths
    for obj in datas:
        raw_path = obj['Image'] if obj.get('Image') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['Image'] = f"https://app.herofashion.com/pro_image/{filename}"
        else:
            obj['Image'] = ""
    return render(request, 'powerbi/machineu.html', {'datas': datas})

def hru(request):
    datas = VueOverall1.objects.using('demo1').values()
    # Modify image paths
    for obj in datas:
        raw_path = obj['Image'] if obj.get('Image') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['Image'] = f"https://app.herofashion.com/pro_image/{filename}"
        else:
            obj['Image'] = ""
    return render(request, 'powerbi/hru.html', {'datas': datas})


def unit1(request):
    # Fetch only UNIT-1 data
    datas = VueOverall1.objects.using('demo1').filter(unit='UNIT-1')

    for emp in datas:
        # raw_path = emp.id.photo
        raw_path = emp.Image if emp.Image and emp.Image else None
        if raw_path:
            # Extract filename
            filename = raw_path.split('\\')[-1]
            emp.Image = f"https://app.herofashion.com/staff_images/{filename}"
            # print(f"Employee: {emp.name}, Photo URL: {emp.photo_url}")
        else:
            emp.Image = ""  # fallback if no image

    # Convert queryset to list of dictionaries for JSON use in template
    datas_json = json.dumps(list(datas.values()))
    return render(request, 'powerbi/unit1.html', {'datas_json': datas_json})


def unit2(request):
    datas = VueOverall1.objects.using('demo1').filter(unit='UNIT-2')
    datas_json = json.dumps(list(datas.values()))
    return render(request, 'powerbi/unit2.html', {'datas_json': datas_json})

def U46EMPAND(request):
    datas = OrdOrderOms.objects.using('demo1').filter(abc='A' , u46 ='')
    datas_json = json.dumps(list(datas.values()))
    return render(request, 'powerbi/order_pandas11.html', {'datas_json': datas_json})

def unit3(request):
    datas = VueOverall1.objects.using('demo1').filter(unit='UNIT-3')
    datas_json = json.dumps(list(datas.values()))
    return render(request, 'powerbi/unit3.html', {'datas_json': datas_json})

def unit4(request):
    datas = VueOverall1.objects.using('demo1').filter(unit='UNIT-4')
    datas_json = json.dumps(list(datas.values()))
    return render(request, 'powerbi/unit4.html', {'datas_json': datas_json})


def panda(request):
    queryset = VueOverall1.objects.using('demo1').values()

    # Modify image paths
    for obj in queryset:
        raw_path = obj['Image'] if obj.get('Image') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['Image'] = f"https://app.herofashion.com/pro_image/{filename}"
        else:
            obj['Image'] = ""

    # Optional: Load to DataFrame if you need Pandas features
    df = pd.DataFrame.from_records(queryset)
    # Convert to JSON-serializable format
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def panda_html(request):
    return render(request, 'powerbi/pandas.html')

def ordnewdir(request):
    return render(request, 'powerbi/ordnewdir.html')
def new123(request):
    return render(request, 'powerbi/new123.html')

def order_panda(request):
    queryset = OrdOrderOms.objects.using('demo1').values()
    # Modify image paths
    for obj in queryset:
        raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""

    df = pd.DataFrame.from_records(queryset)

    # Convert to JSON-serializable format
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)


@csrf_exempt
def order_panda_update(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            record_id = data.get("id")      # jobno_oms from frontend
            field = data.get("field")       # e.g. "reference"
            value = data.get("value")       # e.g. "NEW_REF"

           
            order = OrdOrderOms.objects.using('demo1').filter(jobno_oms=record_id).first()
            if not order:
                return JsonResponse({"success": False, "error": f"Order not found for jobno_oms={record_id}"})

            # ✅ CASE 1: Update 'reference' field in Txorderdetstyles
            if field == "reference":
                detail = Txorderdetstyles.objects.using('test').filter(orderno=order.jobno_oms).first()
                if not detail:
                    return JsonResponse({"success": False, "error": f"No matching Txorderdetstyles for orderno={order.jobno_oms}"})
                
                detail.reference = value
                detail.save(using='test')
                return JsonResponse({"success": True, "message": "Reference updated successfully"})
            
            elif field == "quality_controller":
                # Fetch employee
                employee = Memployees.objects.using('test').filter(name__iexact=value).first()
                if not employee:
                    return JsonResponse({"success": False, "error": f"No employee found with name '{value}'"})
                # Check the record exists
                record_exists = Txorderdetstyles.objects.using('test').filter(orderno=order.jobno_oms).exists()
                print("Record exists in DB?", record_exists)

                if not record_exists:
                    return JsonResponse({"success": False, "error": f"No Txorderdetstyles record found for orderno={order.jobno_oms}"})

                # Perform the update
                updated = Txorderdetstyles.objects.using('test').filter(orderno=order.jobno_oms).update(
                    qltycontrollerid=employee.id
                )
                print("Rows updated:", updated)

                if updated == 0:
                    return JsonResponse({"success": False, "error": "Update failed. No rows affected."})

                return JsonResponse({"success": True, "message": "Quality controller updated successfully"})




            elif field == "final_delivery_date":
                detail = Txorderdetstyles.objects.using('test').filter(orderno=order.jobno_oms).first()
                if not detail:
                    return JsonResponse({"success": False, "error": f"No matching Txorderdetstyles for orderno={order.jobno_oms}"})

                # Convert input string to proper date
                try:
                    # Example input format: "27-07-2025"
                    dt = datetime.strptime(value, "%d-%m-%y").date()  # For DateField
                    # dt = datetime.strptime(value, "%d-%m-%Y").date()  # for DateField
                except ValueError:
                    return JsonResponse({"success": False, "error": "Invalid date format. Expected DD-MM-YYYY."})

                detail.finaldelvdate = dt
                detail.save(using='test')
                return JsonResponse({"success": True, "message": "Final delivery date updated successfully"})


            elif field == "u46":
                updated_count = Txorddetstylzudfs.objects.using('test').filter(
                    orderno=order.jobno_oms,
                    itemid=47
                ).update(value=value)

                if updated_count == 0:
                    return JsonResponse({
                        "success": False,
                        "error": f"No record found for orderno={order.jobno_oms} with itemid=47"
                    })
            elif field == "u7":
                updated_count = Txorddetstylzudfs.objects.using('test').filter(
                    orderno=order.jobno_oms,
                    itemid=7
                ).update(value=value)

                if updated_count == 0:
                    return JsonResponse({
                        "success": False,
                        "error": f"No record found for orderno={order.jobno_oms} with itemid=7"
                    })

                return JsonResponse({"success": True, "message": "U46 value updated successfully"})
                        
            return JsonResponse({"success": False, "error": f"Field '{field}' not allowed for update"})

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)})

    return JsonResponse({"success": False, "error": "Invalid method"})



@csrf_exempt
def get_quality_controllers(request):
    if request.method == "GET":
        employees = Memployees.objects.using('test').values_list("name", flat=True)
        return JsonResponse(list(employees), safe=False)


# @csrf_exempt
# def get_unit_controllers(request):
#     if request.method == "GET":
#         employees = VueQc.objects.using('test').values_list("name", flat=True)
#         return JsonResponse(list(employees), safe=False)

def Order_panda_html(request):
    return render(request, 'powerbi/order_pandas.html')

def view_direct(request):
    return render(request, 'powerbi/view_direct.html')

def testing_api(request):
    queryset = EmpAttendanceFact.objects.using('demo1').values()
    # Modify image paths
    for obj in queryset:
        raw_path = obj['img'] if obj.get('img') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['img'] = f"https://app.herofashion.com/staff_images/{filename}"
        else:
            obj['img'] = ""

    # Optional: Load to DataFrame if you need Pandas features
    df = pd.DataFrame.from_records(queryset)
    # Convert to JSON-serializable format
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def testing (request):
    return render(request,"powerbi/testing.html")


def res (request):
    return render(request,"powerbi/responsive.html")


def ordmatpen(request):
   
    queryset = OrdMaterialplanPen.objects.using('demo1').values()

    df = pd.DataFrame.from_records(queryset)

    # Convert to JSON-serializable format
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def ordmatpen1(request):
 
    return render(request, "powerbi/Fabmatpenresponse.html")



# def fab(request): 
#     queryset = FabKnitprgvsrecd.objects.using('demo1').values()
#     for obj in queryset:
#         raw_path = obj['img_fpath'] if obj.get('img_fpath') else None
#         if raw_path:
#             filename = raw_path.split('\\')[-1]
#             obj['img_fpath'] = f"https://app.herofashion.com//{filename}"
#         else:
#             obj['img_fpath'] = ""

#     data = list(queryset)
#     return JsonResponse(data, safe=False)

def ordst_api(request):
    queryset = OrdStk.objects.using('demo1').values()
    
    # Modify image paths
    for obj in queryset:
        raw_path = obj['orderimage'] if obj.get('orderimage') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['orderimage'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['orderimage'] = ""

    # df = pd.DataFrame.from_records(queryset)
    # data = df.to_dict(orient='records')
    data = list(queryset)
    return JsonResponse(data, safe=False)


def General(request):
    queryset = GeneralDeliveryReport.objects.using('demo1').values()
    df = pd.DataFrame.from_records(queryset)

    # Replace NaN/NaT with None so JSON is valid
    df = df.replace({np.nan: None, pd.NaT: None})

    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def General1(request): 
    return render(request, "powerbi/General.html")


def Fabst(request):
    queryset = FabFabricStatus.objects.using('demo1').values()
    df = pd.DataFrame.from_records(queryset)
    df = df.replace({np.nan: None, pd.NaT: None})
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)


def Fabst1(request):
    return render(request, "powerbi/fabst.html")


def Fabyarn13(request):
    queryset = FabYarn.objects.using('demo1').values()
    querycount = FabYarn.objects.using('demo1').count()

    print("fab count == ", querycount)

    for obj in queryset:
        raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""

    for obj in queryset:
        raw_path = obj['img_fpath'] if obj.get('img_fpath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['img_fpath'] = f"https://app.herofashion.com/pro_image/{filename}"
        else:
            obj['img_fpath'] = ""

    


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    data=list(queryset)
    return JsonResponse(data, safe=False)
    # import urllib.parse
import re
import urllib.parse

def Fabyarn(request):
    queryset = FabYarn.objects.using('demo1').values()

    for obj in queryset:
        raw_path = obj.get('img_fpath')
        if raw_path:

            relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

            relative_url = relative.replace('\\', '/')
           
            encoded_url = urllib.parse.quote(relative_url)
           
            obj['img_fpath'] = f"https://app.herofashion.com/order_image/{encoded_url}"
        else:
            obj['img_fpath'] = ""

    # for obj in queryset:
    #     raw_path = obj.get('mainimagepath')
    #     if raw_path:

    #         relative = raw_path.replace(r'\\adminserver\H\All images\export', '').lstrip('\\')

    #         relative_url = relative.replace('\\', '/')
           
    #         encoded_url = urllib.parse.quote(relative_url)
           
    #         obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{encoded_url}"
    #     else:
    #         obj['mainimagepath'] = ""



    for obj in queryset:
     raw_path = obj.get('mainimagepath')
     if raw_path:
        # Case-insensitive replacement of the prefix
        relative = re.sub(r'(?i)^\\\\adminserver\\H\\All images\\export', '', raw_path).lstrip('\\')

        # Convert backslashes to forward slashes
        relative_url = relative.replace('\\', '/')

        # URL encode the path
        encoded_url = urllib.parse.quote(relative_url)

        # Build the final URL
        obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{encoded_url}"
    else:
        obj['mainimagepath'] = ""



    df = pd.DataFrame.from_records(queryset)
    return JsonResponse(df.to_dict(orient='records'), safe=False)

def Fabyarn1(request):
    return render(request, "powerbi/Fabyarn.html")

# def Fabyarnnew(request):
#     return render(request, "powerbi/Fabnew.html")

def Fabyarnnew(request):
    return render(request, "balamurugan/Fabnew.html")

def Fabyarndir(request):
    return render(request, "powerbi/Fabyarndir.html")

def omstalbal(request):
    queryset = Omsbalancediff.objects.using('tally').values()

    # for obj in queryset:
    #     raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
    #     if raw_path:
    #         filename = raw_path.split('\\')[-1]
    #         obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
    #     else:
    #         obj['mainimagepath'] = ""
    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)



# def fabKnitprgvsrec(request):
#     queryset = FabKnitprgvsrecd.objects.using('demo1').values()

#     for obj in queryset:
#         raw_path = obj['img_fpath'] if obj.get('img_fpath') else None
#         if raw_path:
#             filename = raw_path.split('\\')[-1]
#             obj['img_fpath'] = f"https://app.herofashion.com/order_image/{filename}"
#         else:
#             obj['img_fpath'] = ""

#     df = pd.DataFrame.from_records(queryset)
#     data = df.to_dict(orient='records')
#     return JsonResponse(data, safe=False)




# def fabKnitprgvsrec(request):
#     queryset = FabKnitprgvsrecd.objects.using('demo1').values()

#     for obj in queryset:
#         raw_path = obj.get('img_fpath')
#         if raw_path:
#             # remove network root
#             relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

#             # convert backslash → slash
#             relative_url = relative.replace('\\', '/')

#             obj['img_fpath'] = f"https://app.herofashion.com/order_image/{relative_url}"
#         else:
#             obj['img_fpath'] = ""

#     df = pd.DataFrame.from_records(queryset)
#     return JsonResponse(df.to_dict(orient='records'), safe=False)



# import urllib.parse

# def fabKnitprgvsrec(request):
#     queryset = FabKnitprgvsrecd.objects.using('demo1').values()

#     for obj in queryset:
#         raw_path = obj.get('img_fpath')
#         if raw_path:

#             relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

#             relative_url = relative.replace('\\', '/')
           
#             encoded_url = urllib.parse.quote(relative_url)
           
#             obj['img_fpath'] = f"https://app.herofashion.com/order_image/{encoded_url}"
#         else:
#             obj['img_fpath'] = ""

#     df = pd.DataFrame.from_records(queryset)
#     return JsonResponse(df.to_dict(orient='records'), safe=False)

 

def fabKnitprgvsrec1(request):
    return render(request, "powerbi/Fabknit.html")

def empattdir(request):
    return render(request, "powerbi/empattdir.html")
# def YarnPovspinew(request): 
#     queryset = YarnPovspi.objects.using('demo1').values()

#     for obj in queryset:
#         raw_path = obj['img_fpath'] if obj.get('img_fpath') else None
#         if raw_path:
#             filename = raw_path.split('\\')[-1]
#             obj['img_fpath'] = f"https://app.herofashion.com/all_image/{filename}"
#         else:
#             obj['img_fpath'] = ""

#     df = pd.DataFrame.from_records(queryset)

#     # Replace NaN/NaT with None so JSON is valid
#     df = df.replace({np.nan: None, pd.NaT: None})

#     data = df.to_dict(orient='records')
#     return JsonResponse(data, safe=False)

def YarnPovspinew(request):
    queryset = YarnPovspi.objects.using('demo1').values()

    for obj in queryset:
        raw_path = obj['img_fpath'] if obj.get('img_fpath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['img_fpath'] = f"https://app.herofashion.com/order_image/{filename}"
        else:
            obj['img_fpath'] = ""

    data = list(queryset)
    return JsonResponse(data, safe=False)
 
def YarnPovspi1(request):
    return render(request, "powerbi/Yarnpopi.html")

# def PrintRgb(request):
#     # Fetch all records from PrintNew table in 'demo1' DB
#     queryset = PrintNew.objects.using('demo1').values()

#     for obj in queryset:
#         raw_path = obj.get('prnfile1')
#         if raw_path:
#             # Extract filename from Windows path
#             filename = raw_path.split('\\')[-1]
#             # filename_encoded = quote(filename)
#             # Replace path with URL format
#             obj['prnfile1'] = f"https://app.herofashion.com/all_image/{filename}"
#         else:
#             obj['prnfile1'] = ""

#     # Convert queryset of dicts into DataFrame
#     df = pd.DataFrame.from_records(queryset)

#     # Replace NaN/NaT with None for JSON compatibility
#     df = df.replace({np.nan: None, pd.NaT: None})

#     # Convert back to list of dicts for JsonResponse
#     data = df.to_dict(orient='records')

#     return JsonResponse(data, safe=False)

def PrintRgb(request):
    # Fetch all records from PrintNew table in 'demo1' DB
    queryset = PrintNew.objects.using('demo1').values()

    for obj in queryset:
        raw_path = obj.get('prnfile1')
        if raw_path:
            # Extract filename from Windows path
            filename = raw_path.split('\\')[-1]
            # filename_encoded = quote(filename)
            # Replace path with URL format
            obj['prnfile1'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['prnfile1'] = ""

    for obj in queryset:
        raw_path = obj.get('img_fpath')
        if raw_path:
            # Extract filename from Windows path
            filename = raw_path.split('\\')[-1]
            # filename_encoded = quote(filename)
            # Replace path with URL format
            obj['img_fpath'] = f"https://app.herofashion.com/order_image/{filename}"
        else:
            obj['img_fpath'] = ""

    # Convert queryset of dicts into DataFrame
    df = pd.DataFrame.from_records(queryset)

    # Replace NaN/NaT with None for JSON compatibility
    df = df.replace({np.nan: None, pd.NaT: None})

    # Convert back to list of dicts for JsonResponse
    data = df.to_dict(orient='records')

    return JsonResponse(data, safe=False)

def PrintRgb1(request):
    return render(request, "powerbi/Printing.html")
def Printingnewdir(request):
    return render(request, "powerbi/Printingnewdir.html")


def Allotpen(request):
    queryset = AllotPen.objects.using('demo1').values()
    
    for obj in queryset:
        raw_path = obj.get('mainimagepath')
        if raw_path:
            # Extract filename from Windows path
            filename = raw_path.split('\\')[-1]
            # filename_encoded = quote(filename)
            # Replace path with URL format
            obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""


    data =list(queryset)
    return JsonResponse(data, safe=False)


def Allotpen1(request):
    return render(request, "powerbi/Allotpen.html")

def Allotpendir(request):
    return render(request, "powerbi/Allotpendir.html")


def non_pandas(request):
    queryset = EmpAttendanceFact.objects.using('demo1').values()
    # Modify image paths
    for obj in queryset:
        raw_path = obj['img'] if obj.get('img') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['img'] = f"https://app.herofashion.com/staff_images/{filename}"
        else:
            obj['img'] = ""

    data = list(queryset)
    return JsonResponse(data, safe=False)

# def order1234(request):

#     queryset = Txorderdetstyles.objects.using('test').filter(orderno="J6542A").values()

#     queryset1 = Txorddetstylzudfs.objects.using('test').filter(orderno="J6542A",itemid="46",value="R").values()
    

#     data = list(queryset,queryset1)
#     return JsonResponse(data, safe=False)

def order1234(request):
    order_details = list(
        Txorderdetstyles.objects.using('test')
        .filter(orderno="J6542A")
        .values()
    )

    extra_details = list(
        Txorddetstylzudfs.objects.using('test')
        .filter(orderno="J6542A", itemid="46",)
        .values()
    )

    # Create a lookup by orderno
    extra_map = {}
    for e in extra_details:
        extra_map[e['orderno']] = e  # if multiple per orderno, handle differently

    # Merge matching extra fields into each order_detail
    for o in order_details:
        extra = extra_map.get(o['orderno'], {})
        o['itemid'] = extra.get('itemid', '')
        o['value'] = extra.get('value', '')

    return JsonResponse(order_details, safe=False)

def order_new(request):
    return render(request, "powerbi/order_new.html")

def new_web(request):
    return render(request, "powerbi/new_web.html")

def non_pandas_1(request):
    return render(request, "powerbi/non_pandas_1.html")
def Ordsampst(request):
    queryset = OrdSampleStatus1.objects.using('demo1').values()

    for obj in queryset:
        raw_path = obj['img'] if obj.get('img') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['img'] = f"https://app.herofashion.com/order_image/{filename}"
        else:
            obj['img'] = ""

    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)


def Ordsampst1(request):
    return render(request, "powerbi/ordsamst.html")

def nested_ag_grid(request):
    return render(request, "powerbi/nested_ag_grid.html")


def web_socket(request):
    queryset = TBuyer.objects.using('testing').values()
    data = list(queryset)
    return JsonResponse(data, safe=False)

def torder (request):
    queryset = TOrder.objects.using('testing').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False) 

def web_socket1(request):
    return render(request, "powerbi/webs.html")

def live_data(request):
    return render(request, "powerbi/live_data.html")

def ore_udf_html(request):
    return render(request, "powerbi/ore_udf.html")

def aggridlic(request):
    return render(request, "powerbi/aggridlic.html")


def web_socketord(request):
    queryset = OrdUdfCompleteK.objects.using('demo1').values()
def ore_udf1(request):
    queryset = OrdUdf.objects.using('demo1').values()
    data = list(queryset)
    return JsonResponse(data, safe=False)


def web_socketord1(request):
    return render(request, "powerbi/ordweb.html")
@csrf_exempt
def ordudf_update(request, pk):
    if request.method == 'POST':
        record = get_object_or_404(OrdUdf.objects.using('demo1'), pk=pk)
        form = OrdUdfForm(request.POST, instance=record)
        if form.is_valid():
            form.save()
            return JsonResponse({'status': 'success'})
        else:
            return JsonResponse({'status': 'error', 'errors': form.errors}, status=400)
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)

@csrf_exempt
def ordudf_delete(request, pk):
    if request.method == 'DELETE':
        record = get_object_or_404(OrdUdf.objects.using('demo1'), pk=pk)
        record.delete()
        return JsonResponse({'status': 'deleted'})
    return JsonResponse({'status': 'error', 'message': 'Invalid method'}, status=405)


def over_web(request):
    ov = VueOverall1.objects.using('demo1').values()
    data = list(ov)
    return JsonResponse(data, safe=False)


def over_web1(request):
    return render(request, "powerbi/over.html")

def ordcon(request):
    return render(request, "powerbi/order_pandas1.html")

def keerthana(request):
    return render(request, "powerbi/keerthanamuspdir.html")

# def mbuyer(request):
#     queryset = Mbuyers.objects.using('test').values()
#     data =list(queryset)
#     return JsonResponse(data, safe=False)

def mbuyer(request):
    queryset = (
        Txorderdetstyles.objects
        .using('test')
        .select_related('customerid') 
        .all()
        .values(
            'orderno',
            'no',
            'year',
            'itemno',
            'date',
            'ordertype',
            'customerid__id',
            'customerid__name',
            'customerid__alias',
            'customerid__email',
            'customerid__city',
        )
    )

    data = list(queryset)
    return JsonResponse(data, safe=False)

def msublier(request):
    queryset = (
        Txorderdetstyles.objects
        .using('test')
        .select_related('productionid') 
        .all()
        .values(
            'orderno',
            'no',
            'year',
            'itemno',
            'date',
            'ordertype',
            'productionid__id',
            'productionid__name',
            'productionid__alias',
            'productionid__code',
            'productionid__address1',
        )
    )

    data = list(queryset)
    return JsonResponse(data, safe=False)


def company(request):
    queryset = (
        Txorderdetstyles.objects
        .using('test')
        .select_related('companyid') 
        .all()
        .values(
            'orderno',
            'no',
            'year',
            'itemno',
            'date',
            'ordertype',
            'companyid__company_name',
           
        )
    )

    data = list(queryset)
    return JsonResponse(data, safe=False)

def accessory(request):
    queryset = AccPlanPoPiPlusMinus.objects.using('demo1').values()  # Replace VueOverall1 with your actual model
    data = list(queryset)  # Convert the QuerySet to a list
    return JsonResponse(data, safe=False)

def accessory1(request):
    return render(request, "powerbi/accessory.html")


from django.http import JsonResponse
from .models import AccImage

def accessory_image(request):
    queryset = AccImage.objects.using('demo1').values(
        'orderno', 'grp', 'descr', 'colour', 'siz', 'acctype', 'image'
    )

    data = list(queryset)

    # Convert image field to full URL
    BASE_URL = "https://app.herofashion.com/all_image/"

    for obj in data:
        raw_path = obj.get('image')

        if raw_path:
            # Example: "C:\\Sample\\Folder\\image01.jpg" → "image01.jpg"
            filename = str(raw_path).replace("\\", "/").split("/")[-1]
            obj['image'] = BASE_URL + filename
        else:
            obj['image'] = ""   # or a placeholder

    return JsonResponse(data, safe=False)

def accessory_image1(request):
    return render(request, "powerbi/Accessory_dir_image.html")

def accessory_po(request):
    queryset = AccPoVsPi.objects.using('demo1').values()  # Replace VueOverall1 with your actual model
    data = list(queryset)  # Convert the QuerySet to a list
    return JsonResponse(data, safe=False)

def accessory_po1(request):
    return render(request, "powerbi/Accessory_podir.html")



def accessory_in(request):
    queryset = AccessoryInwardPending.objects.using('demo1').values()  # Replace VueOverall1 with your actual model
    data = list(queryset)  # Convert the QuerySet to a list
    return JsonResponse(data, safe=False)

def accessory_in1(request):
    return render(request, "powerbi/Accessory_inward.html")

def vue_overall1_data(request):
    """Fetch data for VueOverall1 AG Grid"""
    data = list(VueOverall1.objects.using("demo1").values(
        "jobno", "o_ordqty", "o_merch", "Image", "unit",
        "topbottom_des", "clr", "bc", "sew", "tc", "fc", "ir", "pac",
        "o_buyer", "stylename"
    ))

    # Convert Image path to full URL
    BASE_URL = "https://app.herofashion.com/all_image/"
    for obj in data:
        raw_img = obj.get("Image")
        if raw_img:
            filename = str(raw_img).replace("\\", "/").split("/")[-1]
            obj["Image"] = f"{BASE_URL}{filename}"
        else:
            obj["Image"] = ""
    return JsonResponse(data, safe=False)

def vue_overall1(request):
    return render(request, "powerbi/overall_agrid.html")

def Ordlicen(request):
    return render(request, "powerbi/Ordlicen.html")
def datatable_order(request):
    return render(request, "powerbi/datatable_order.html")

def overall1(request):
    return render(request, "powerbi/overall1.html")
def over(request):
    return render(request, "powerbi/stock_17.html")
def agmaster(request):
    return render(request, "powerbi/agmaster.html")

def nested_ag_gridcopy21(request):
    return render(request, "powerbi/nested_ag_gridcopy2.html") 

    # df = pd.DataFrame.from_records(queryset)
    # data = df.to_dict(orient='records')
    # return JsonResponse(data, safe=False)

def knitst(request):
    queryset = KnittingStatus.objects.using('demo1').values()

    for obj in queryset:
        raw_path = obj.get('img_fpath')
        if raw_path:

            relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

            relative_url = relative.replace('\\', '/')
           
            encoded_url = urllib.parse.quote(relative_url)
           
            obj['img_fpath'] = f"https://app.herofashion.com/order_image/{encoded_url}"
        else:
            obj['img_fpath'] = ""

    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def knitprogpen(request):
    queryset = FabKnitProgramPendingK.objects.using('demo1').values()
def Yarnpurst(request):
    queryset = YarnPurchaseStatus.objects.using('demo1').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def YarnProcess1(request):
    queryset = YarnProcess.objects.using('demo1').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)

def VueYarnStock1(request):
    queryset = VueYarnStock.objects.using('demo1').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False) 

def FabKnitYarnSummary1(request):
    queryset = FabKnitYarnSummary.objects.using('demo1').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False) 

# def FabKnitYarnSummary1(request):
#     queryset = list(FabKnitYarnSummary.objects.using('demo1').values())  # Force evaluation
#     df = pd.DataFrame.from_records(queryset)
#     data = df.to_dict(orient='records')
#     return JsonResponse(data, safe=False)

def Paymentdt1(request):
    queryset = Paymentdt.objects.using('demo1').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False) 


from collections import defaultdict
from django.http import JsonResponse


# def grid_api(request):

#     # 1. Load all employees (grid1) in ONE query
#     grid1 = list(VueAdGrid1.objects.using('demo').values(
#         'id', 'name', 'dept', 'dt', 'pers', 'm','sv','mins','photo','salary','category'
#     ).order_by('-dt', 'dept', 'pers', 'name'))

#     for obj in grid1:
#         raw_path = obj['photo'] if obj.get('photo') else None
#         if raw_path:
#             filename = raw_path.split('\\')[-1]
#             obj['photo'] = f"https://app.herofashion.com/staff_images/{filename}"
#         else:
#             obj['photo'] = ""

#     # 2. Load all details (grid2) in ONE query
#     grid2_all = VueAdGrid2.objects.using('demo').values(
#         'empid', 'dt', 'jobno', 'topbottom_des', 'prodqty', 'process_des', 'm','mainimagepath'
#     )

#     for obj in grid2_all:
#         raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
#         if raw_path:
#             filename = raw_path.split('\\')[-1]
#             obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
#         else:
#             obj['mainimagepath'] = ""

#     # 3. Group grid2 results by (empid + dt)
#     grouped_details = defaultdict(list)
#     total_prodqty_map = defaultdict(int)
#     for d in grid2_all:
#         key = (d['empid'], d['dt'])
#         grouped_details[key].append({
#             "jobno": d["jobno"],
#             "topbottom_des": d["topbottom_des"],
#             "prodqty": d["prodqty"],
#             "process_des": d["process_des"],
#             "m": d["m"],
#             "mainimagepath":d["mainimagepath"],
#         })
#         total_prodqty_map[key] += d["prodqty"]

#     # 4. Attach grouped details to grid1 rows
#     result = []
#     for row in grid1:
#         key = (row['id'], row['dt'])
#         result.append({
#             "id": row["id"],
#             "name": row["name"],
#             "salary": row["salary"],
#             "photo":row["photo"],
#             "dept": row["dept"],
#             "category": row["category"],
#             "dt": row["dt"],
#             "pers": row["pers"],
#             "m": row["m"],
#             "sv": row["sv"],
#             "mins": row["mins"],
#             "details": grouped_details.get(key, []),
#             "total_prodqty": total_prodqty_map.get(key, 0)
#         })

#     return JsonResponse(result, safe=False)





def grid_api(request):

    # 1. Load all employees (grid1) in ONE query
    grid1 = list(VueAdGrid1.objects.using('demo').values(
        'id', 'name', 'dept', 'dt', 'pers', 'm','sv','mins','photo','salary','category'
    ).order_by('-dt', 'dept', 'pers', 'name'))

    for obj in grid1:
        raw_path = obj['photo'] if obj.get('photo') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['photo'] = f"https://app.herofashion.com/staff_images/{filename}"
        else:
            obj['photo'] = ""

    # 2. Load all details (grid2) in ONE query
    grid2_all = VueAdGrid2.objects.using('demo').values(
        'empid', 'dt', 'jobno', 'topbottom_des', 'prodqty', 'process_des','mistake_des', 'm','mainimagepath'
    )

    for obj in grid2_all:
        raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""

    # 3. Group grid2 results by (empid + dt)
    grouped_details = defaultdict(list)
    total_prodqty_map = defaultdict(int)
    has_bit_checking = defaultdict(bool)

    # has_bit_checking = defaultdict(bool)

    for d in grid2_all:
        key = (d['empid'], d['dt'])
        process_value = d["process_des"] or d["mistake_des"] or ""
        # Bit Checking logic
        if process_value == "Bit Checking":
            prodqty_value = d["prodqty"]
            m_value = d["prodqty"]*0.6     # show prodqty in m
            has_bit_checking[key] = True
        else:
            prodqty_value = d["prodqty"]
            m_value = d["m"]             # original m

        # Append details
        grouped_details[key].append({
            "jobno": d["jobno"],
            "topbottom_des": d["topbottom_des"],
            "prodqty": prodqty_value,
            "process_des": process_value,
            "m": round(m_value),
            "mainimagepath": d["mainimagepath"],
        })

        # Count production total
        total_prodqty_map[key] += d["prodqty"]

    # 4. Build final result
    result = []
    for row in grid1:
        key = (row['id'], row['dt'])   # <-- matches empid + dt

        # top m logic
        if has_bit_checking[key]:
            final_m = float(total_prodqty_map[key]*0.6)
        else:
            final_m = float(row["m"] or 0)  # real DB m


        if has_bit_checking[key]:
            mins = float(row["mins"] or 0)  # avoid None
            if mins > 0:
                calculated_pers = (final_m / mins) * 100
            else:
                calculated_pers = 0
        else:
            # Use real DB value (if None -> make 0)
            calculated_pers = float(row.get("pers") or 0)

        result.append({
            "id": row["id"],
            "name": row["name"],
            "salary": row["salary"],
            "photo": row["photo"],
            "dept": row["dept"],
            "category": row["category"],
            "dt": row["dt"],
            # "pers": row["pers"],
            "pers": round(float(calculated_pers), 2),   # 100% safe
            "m": round(final_m),
            "sv": row["sv"],
            "mins": row["mins"],
            "details": grouped_details.get(key, []),
            "total_prodqty": total_prodqty_map.get(key, 0),
        })

    return JsonResponse(result, safe=False)







def grid_api1ord(request):

    # 1. Load all employees (grid1) in ONE query
    grid1 = list(OrdOrderOms.objects.using('demo1').values(
        'jobno_oms', 'mainimagepath', 'abc', 'buyer_sh', 'company_name', 'finaldelvdate','reference','order_follow_up','production_unit','director_sample_order'
    ).order_by('-jobno_oms', 'abc', 'company_name', 'production_unit'))

    for obj in grid1:
        raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"https://app.herofashion.com/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""

    # 2. Load all details (grid2) in ONE query
    grid2_all = FabYarn.objects.using('demo1').values(
        'orderno', 'clr', 'fabric', 'supplier', 'fabty', 'dia', 'img_fpath','rate_weight'
    )

    for obj in grid2_all:
        raw_path = obj.get('img_fpath')
        if raw_path:

            relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

            relative_url = relative.replace('\\', '/')
           
            encoded_url = urllib.parse.quote(relative_url)
           
            obj['img_fpath'] = f"https://app.herofashion.com/order_image/{encoded_url}"
        else:
            obj['img_fpath'] = ""

    grid3 = list(PrintRgbAlt.objects.using('demo1').values(
        'jobno_joint', 'prnfile1', 'prnclr','top_bottom','rgb', 'print_colours','print_size_details', 'print_emb_ground_colour_rgb', 'clrcomb','jobno_print_new_rgb','print_type','print_img_pen','print_description','rgb','top_bottom','print_screen_1','print_screen_2','print_screen_3','inside_outside_print_emb','individual_part_print_emb'
    ).order_by('-jobno_joint', 'prnclr', 'clrcomb', 'print_type'))
          

    for obj in grid3:
            raw_path = obj.get('prnfile1')

            if raw_path:
                # Remove network path
                relative = raw_path.replace(
                    r'\\10.1.21.11\d\Order_Images', ''
                ).lstrip('\\')

                # Convert Windows path to URL path
                relative_url = relative.replace('\\', '/')

                # ✅ Encode URL (space -> %20)
                encoded_url = urllib.parse.quote(relative_url, safe='/')

                obj['prnfile1'] = f"https://app.herofashion.com/order_image/{encoded_url}"
            else:
                obj['prnfile1'] = ""
          
    # for obj in grid3:
    #     raw_path = obj.get('prnfile1')
    #     if raw_path:

    #         relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

    #         relative_url = relative.replace('\\', '/')
           
    #         encoded_url = urllib.parse.quote(relative_url)
           
    #         obj['prnfile1'] = f"https://app.herofashion.com/order_image/{encoded_url}"
    #     else:
    #         obj['prnfile1'] = ""


    # 3. Group grid2 results by (empid + dt)
    grouped_details = defaultdict(list)
    grouped_details1 = defaultdict(list)
    for d in grid2_all:
        key = (d['orderno'])
            #    , d['clr'])
        grouped_details[key].append({
            "jobno": d["orderno"],
            "topbottom_des": d["clr"],
            "prodqty": d["fabric"],
            "process_des": d["supplier"],
            "m": d["fabty"],
            "mainimagepath":d["img_fpath"],
        })
    for g in grid3:
        key = (g['jobno_joint'])
            #    , d['clr'])
        grouped_details1[key].append({
            "jobno": g["jobno_joint"],
            "topbottom_des": g["prnclr"],
            "prodqty": g["clrcomb"],
            "process_des": g["jobno_print_new_rgb"],
            "m": g["print_img_pen"],
            "mainimagepath":g["prnfile1"],
            "print_type":g["print_type"],
            "print_description":g["print_description"],
            "print_screen_1":g["print_screen_1"],
            "print_screen_2":g["print_screen_2"],
            "print_screen_3":g["print_screen_3"],
            "inside_outside_print_emb":g["inside_outside_print_emb"],
            "individual_part_print_emb":g["individual_part_print_emb"],
            "top_bottom":g["top_bottom"],
            "print_colours":g["print_colours"],
            "prnfile1":g["prnfile1"],
            "rgb":g["rgb"],
        })
    # 4. Attach grouped details to grid1 rows
    result = []
    for row in grid1:
        key = (row['jobno_oms'])
            #    , row['dt'])
        result.append({ 
            "id": row["jobno_oms"],
            "name": row["abc"],
            "photo":row["mainimagepath"],
            "dept": row["buyer_sh"],
            "dt": row["finaldelvdate"],
            "pers": row["reference"],
            "m": row["order_follow_up"],
            "sv": row["production_unit"],
            "mins": row["director_sample_order"],
            # "mins1": row["abc"],
            "Fabric": grouped_details.get(key, []),
            "Printing":grouped_details1.get(key, [])
        })
     
    return JsonResponse(result, safe=False)


def orderstyles(request):
    query = Txorderdetstyles.objects.using('test').values()
    da_count = Txorderdetstyles.objects.using('test').values().count()
    print("Total Records in Txorderdetstyles:", da_count)
    data = list(query)
    return JsonResponse(data, safe=False)


@csrf_exempt
def create_gateinward(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            # Extract fields
            dcno = data.get('dcno')
            inwardtype = data.get('inwardtype')
            party = data.get('party')
            date_str = data.get('date')
            quantity = data.get('quantity')
            uom = data.get('uom')
            verified = data.get('verified')
            dates_str = data.get('dates')
            altuom = data.get('altuom')
            altqty = data.get('altqty')
            vehno = data.get('vehno')
            approve = data.get('approve')

            # Parse dates
            parsed_date = parse_date(date_str) if date_str else None
            parsed_dates = parse_date(dates_str) if dates_str else None

            if date_str and not parsed_date:
                return JsonResponse({'error': 'Invalid date format. Use YYYY-MM-DD.'}, status=400)

            # Create record (exclude computed columns like DateInt1)
            inward = Gateinward.objects.using('demo1').create(
                dcno=dcno,
                inwardtype=inwardtype,
                party=party,
                date=parsed_date,
                quantity=quantity,
                uom=uom,
                verified=verified,
                dates=parsed_dates,
                altuom=altuom,
                altqty=altqty,
                vehno=vehno,
                approve=approve
            )

            return JsonResponse({
                'message': 'Gate inward created successfully',
                'data': {
                    'inwardno': inward.inwardno,
                    'dcno': inward.dcno,
                    'inwardtype': inward.inwardtype,
                    'party': inward.party,
                    'date': str(inward.date) if inward.date else None,
                    'quantity': inward.quantity,
                    'uom': inward.uom,
                    'verified': inward.verified,
                    'dates': str(inward.dates) if inward.dates else None,
                    'altuom': inward.altuom,
                    'altqty': inward.altqty,
                    'vehno': inward.vehno,
                    'approve': inward.approve
                }
            }, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format.'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Only POST method is allowed.'}, status=405)


import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.dateparse import parse_datetime 
from .models import Gateinward,InwardCompare,MVehicle,Vehno,Vpartymast

@csrf_exempt
def gateinward_api(request):
   
    if request.method == 'POST':

        try:
            data = json.loads(request.body)
            date_str = data.get('date')

            parsed_date = None
            if date_str:
                parsed_date = parse_datetime(date_str)
                if not parsed_date:
                    return JsonResponse({'error': f"'{date_str}'(YYYY-MM-DDTHH:MM:SS)."}, status=400)


            inward = Gateinward.objects.using('demo1').create(
                dcno=data.get('dcno'),
                inwardtype=data.get('inwardtype'),
                party=data.get('party'),
                date=parsed_date,
                quantity=data.get('quantity'),
                uom=data.get('uom'),
                verified=data.get('verified'),
                altuom=data.get('altuom'),
                altqty=data.get('altqty'),
                vehno=data.get('vehno'),
                approve=data.get('approve')
            )

            return JsonResponse({'message': 'Successfully Created', 'inwardno': inward.inwardno}, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    elif request.method == 'PUT':
 
        try:
            data = json.loads(request.body)
            inwardno = data.get('inwardno')
            if not inwardno:
                return JsonResponse({'error': 'Required for inwardno to Update'}, status=400)

            try:
                inward = Gateinward.objects.using('demo1').get(inwardno=inwardno)
            except Gateinward.DoesNotExist:
                return JsonResponse({'error': 'Inwardno does not exist'}, status=404)

      
            for key, value in data.items():
                if key == 'date' or key == 'dates': 
                    if value:
                        parsed_date = parse_datetime(value)
                        if not parsed_date:
                            return JsonResponse({'error': f"'{value}' (YYYY-MM-DDTHH:MM:SS)."}, status=400)
                        setattr(inward, key, parsed_date)
                    else:
                        setattr(inward, key, None) 
                elif hasattr(inward, key):
                    setattr(inward, key, value)


            inward.save(using='demo1')

            return JsonResponse({'message': 'Successfully Updated', 'inwardno': inward.inwardno}, status=200)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    else:
        return JsonResponse({'error': 'POST and PUT Methods are allowed '}, status=405)
    
    
def InwardCompare1(request):
    queryset = InwardCompare.objects.using('demo1').values()  # Replace VueOverall1 with your actual model
    data = list(queryset)  # Convert the QuerySet to a list
    return JsonResponse(data, safe=False)

def Mveh(request):
    queryset = MVehicle.objects.using('demo1').values()  # Replace VueOverall1 with your actual model
    data = list(queryset)  # Convert the QuerySet to a list
    return JsonResponse(data, safe=False)

def veh(request):
    queryset = Vehno.objects.using('demo1').values()  # Replace VueOverall1 with your actual model
    data = list(queryset)  # Convert the QuerySet to a list
    return JsonResponse(data, safe=False)


def vparty(request):
    queryset = Vpartymast.objects.using('demo1').values()

    data = list(queryset)
    return JsonResponse(data, safe=False)

def gate (request):
    queryset = Gateinward.objects.using('demo1').values()

    data = list(queryset)
    return JsonResponse(data, safe=False)
def inw (request):
    queryset = Inward.objects.using('demo1').values()

    data = list(queryset)
    return JsonResponse(data, safe=False)

# def msup(request):
#     queryset = Msup.objects.using('demo1').values()

#     data = list(queryset)
#     return JsonResponse(data, safe=False)




# @csrf_exempt
# def create_buyer(request):
#     if request.method == 'POST':
#         try:
#             # Manually parse the JSON data from the request body
#             data = json.loads(request.body)

#             # Manually extract and validate data
#             buyer_id = data.get('buyerid')
#             buyer_name = data.get('buyername')
#             order_no = data.get('orderno')
#             date_str = data.get('date')
#             guid = data.get('guid')
#             refresh = data.get('refresh')

#             # Basic validation
#             if not buyer_id:
#                 return JsonResponse({'error': 'buyerid is required.'}, status=400)

#             # Parse date string to a Python date object
#             parsed_date = parse_date(date_str) if date_str else None
#             if date_str and not parsed_date:
#                  return JsonResponse({'error': 'Invalid date format. Use YYYY-MM-DD.'}, status=400)

#             # Create and save the model instance
#             buyer = TBuyer.objects.using('testing').create(
#                 buyerid=buyer_id,
#                 buyername=buyer_name,
#                 orderno=order_no,
#                 date=parsed_date,
#                 guid=guid,
#                 refresh=refresh,
#             )

#             # Return a success JSON response
#             return JsonResponse({
#                 'message': 'Buyer created successfully',
#                 'buyer_id': buyer.buyerid,
#                 'buyer_name': buyer.buyername
#             }, status=201)

#         except json.JSONDecodeError:
#             return JsonResponse({'error': 'Invalid JSON format.'}, status=400)
#         except Exception as e:
#             # Handle other potential errors like database issues
#             return JsonResponse({'error': str(e)}, status=500)

#     else:
#         return JsonResponse({'error': 'Only POST method is allowed.'}, status=405)
    


import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.dateparse import parse_datetime
from .models import Gateinward 

@csrf_exempt
def update_inward_by_inwardno(request, inwardno):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            try:
           
                inward = Gateinward.objects.using('demo1').get(inwardno=inwardno)
            except Gateinward.DoesNotExist:
                return JsonResponse({'error': 'Inwardno does not exist'}, status=404)

            for key, value in data.items():
                if key == 'date' or key == 'dates': 
                    if value:
                        parsed_date = parse_datetime(value)
                        if not parsed_date:
                            return JsonResponse({'error': f"'{value}' is not a valid datetime format (YYYY-MM-DDTHH:MM:SS)."}, status=400)
                        setattr(inward, key, parsed_date)
                    else:
                        setattr(inward, key, None) 
                elif hasattr(inward, key):
                    setattr(inward, key, value)

            inward.save(using='demo1')

            return JsonResponse({'message': 'Successfully Updated', 'inwardno': inward.inwardno}, status=200)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
    
        return JsonResponse({'error': 'PUT Method is required'}, status=405)
    




def corarlck1(request):
    queryset = Corarlck.objects.using('testing').values()


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)


def CoraRollcheck1(request):
    queryset = CoraRollcheck.objects.using('demo').values()
    for obj in queryset:
        raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"https://app.herofashion.com/order_image/{filename}"
        else:
            obj['mainimagepath'] = ""
 

    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)



def coraaemp(request):
    queryset = Coraemp.objects.using('main').values()

    for obj in queryset:
        raw_path = obj['photo'] if obj.get('photo') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['photo'] = f"https://app.herofashion.com/staff_images/{filename}"
        else:
            obj['photo'] = ""


    df = pd.DataFrame.from_records(queryset)
    data = df.to_dict(orient='records')
    return JsonResponse(data, safe=False)


# your_app_name/views.py
import json
from datetime import date, datetime
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import IntegrityError
from .models import Corarlck


@csrf_exempt 
def create_corarlck_record(request):
    # CRITICAL: Define the database alias requested by the user
    DB_ALIAS = 'testing' 

    if request.method == 'POST':
        try:
            # Determine if the request body is JSON or standard form data
            if 'application/json' in request.content_type:
                 data = json.loads(request.body)
            else:
                 data = request.POST.dict()

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format in request body.'}, status=400)

        try:
            # Manual Validation and Type Conversion
            rollno_val = data.get('rollno')
            if not rollno_val:
                return JsonResponse({'error': 'rollno is a required field.'}, status=400)

            dt_val = data.get('dt')
            if dt_val and isinstance(dt_val, str):
                dt_val = datetime.strptime(dt_val, '%Y-%m-%d').date()
            elif not dt_val:
                dt_val = date.today()

            # Create the new model instance in memory
            new_record = Corarlck(
                dt=dt_val,
                rollno=rollno_val,
                m1=data.get('m1'), m2=data.get('m2'), m3=data.get('m3'),
                m4=data.get('m4'), m5=data.get('m5'), m6=data.get('m6'),
                m7=data.get('m7'), m8=data.get('m8'), m9=data.get('m9'),
                m10=data.get('m10'), m11=data.get('m11'), m12=data.get('m12'),
                remark=data.get('remark'),
                empid=data.get('empid'),
                mins=data.get('mins'),
                dia=data.get('dia'),
            )
            
            # CRITICAL STEP: Save the instance using the 'demo1' alias
            new_record.save(using=DB_ALIAS) 
            
            return JsonResponse({
                'status': 'success',
                'sl_id': new_record.sl,
                'message': f'Record created successfully in database: {DB_ALIAS}'
            }, status=201)
        
        except ValueError as e:
            return JsonResponse({'error': f'Invalid data type provided: {str(e)}'}, status=400)
        except IntegrityError as e:
            return JsonResponse({'error': f'Database integrity error: {str(e)}'}, status=400)
        except Exception as e:
            return JsonResponse({'error': f'An unexpected error occurred: {str(e)}'}, status=500)
            
    else:
        return JsonResponse({'error': 'Only POST method is allowed.'}, status=405)


def assetlinks(request):
    data = [
        {
            "relation": ["delegate_permission/common.handle_all_urls"],
            "target": {
                "namespace": "android_app",
                "package_name": "com.herofashion.app.twa",
                "sha256_cert_fingerprints": [
                    "6C:8B:D7:82:3A:49:2E:84:25:69:57:C0:E7:0F:CC:A9:69:C5:4A:7E:FB:B6:37:F0:19:38:9E:26:D0:ED:22:E9"
                ]
            }
        }
    ]
    return JsonResponse(data, safe=False)



def empd_detail(request, machine_id):
    try:
        # 1. Filter for the specific machine_id
        queryset = EmpDetails.objects.using('demo1').filter(machine_id=machine_id)
        
        # 2. Order by 'sl' in descending order (highest sl first)
        # We assume 'sl' is the correct field name in your model.
        # If 'sl' doesn't exist, replace 'sl' with your correct ordering field name (e.g., 'id' or 'timestamp')
        latest_instance = queryset.order_by('-sl').first()

        if latest_instance is None:
            raise Http404("Employee details not found for the given machine ID.")
        # 3. Manually serialize the single instance into the desired dictionary format
        data = {
            "machine_id": latest_instance.machine_id,
            "r_code": latest_instance.r_code,
            "r_emp": latest_instance.r_emp,
            "h_code": latest_instance.h_code,
            "h_emp": latest_instance.h_emp,
            "sl": latest_instance.sl, 
        }

        # Return the dictionary as a JSON response
        return JsonResponse(data, safe=True)

    except Http404 as e:
        return JsonResponse({'error': str(e)}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

    
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import EmpDetails # Adjust the import path for your model

@csrf_exempt
def create_emp1(request):
    """
    API endpoint to create a new employee details record via POST request.
    """
    if request.method == 'POST':
        try:
            # Manually parse the JSON data from the request body
            data = json.loads(request.body)

            req_machine_id = data.get('machine_id')
            req_r_code = data.get('r_code')
            req_r_emp = data.get('r_emp')
            req_h_code = data.get('h_code')
            req_h_emp = data.get('h_emp')

            if not req_machine_id:
                return JsonResponse({'error': 'machine_id is required.'}, status=400)

            # Create and save the model instance
            buyer_instance = EmpDetails.objects.using('demo1').create(
                machine_id=req_machine_id,
                r_code=req_r_code,
                r_emp=req_r_emp,
                h_code=req_h_code,
                h_emp=req_h_emp,
            )

            # Return a success JSON response
            return JsonResponse({
                'message': 'Employee details created successfully',
                'machine_id': buyer_instance.machine_id,
                'r_code': buyer_instance.r_code
            }, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format. Check your request body.'}, status=400)
        except Exception as e:
            # Handle other potential errors like database connection issues
            return JsonResponse({'error': str(e)}, status=500)

    else:
        # Handle methods other than POST (e.g., GET, PUT, DELETE)
        return JsonResponse({'error': f'Method {request.method} not allowed. Only POST is accepted.'}, status=405)



import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.dateparse import parse_date
from .models import TBuyer,Gateinward

@csrf_exempt
def create_buyer(request):
    if request.method == 'POST':
        try:
            # Manually parse the JSON data from the request body
            data = json.loads(request.body)

            # Manually extract and validate data
            buyer_id = data.get('buyerid')
            buyer_name = data.get('buyername')
            order_no = data.get('orderno')
            date_str = data.get('date')
            guid = data.get('guid')
            refresh = data.get('refresh')

            # Basic validation
            if not buyer_id:
                return JsonResponse({'error': 'buyerid is required.'}, status=400)

            # Parse date string to a Python date object
            parsed_date = parse_date(date_str) if date_str else None
            if date_str and not parsed_date:
                 return JsonResponse({'error': 'Invalid date format. Use YYYY-MM-DD.'}, status=400)

            # Create and save the model instance
            buyer = TBuyer.objects.using('testing').create(
                buyerid=buyer_id,
                buyername=buyer_name,
                orderno=order_no,
                date=parsed_date,
                guid=guid,
                refresh=refresh,
            )

            # Return a success JSON response
            return JsonResponse({
                'message': 'Buyer created successfully',
                'buyer_id': buyer.buyerid,
                'buyer_name': buyer.buyername
            }, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format.'}, status=400)
        except Exception as e:
            # Handle other potential errors like database issues
            return JsonResponse({'error': str(e)}, status=500)

    else:
        return JsonResponse({'error': 'Only POST method is allowed.'}, status=405)


import json
from datetime import datetime
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TBuyer

@csrf_exempt
def update_buyer(request, buyerid):
    if request.method != 'PUT':
        return HttpResponse(status=405)

    try:
        # ✅ Parse JSON safely
        data = json.loads(request.body.decode('utf-8'))

        # ✅ Fetch from correct DB
        try:
            buyer = TBuyer.objects.using('testing').get(buyerid=buyerid)
        except TBuyer.DoesNotExist:
            return JsonResponse({'error': 'Buyer not found'}, status=404)

        # ✅ Update fields safely
        if 'buyername' in data:
            buyer.buyername = data['buyername']

        if 'orderno' in data:
            buyer.orderno = data['orderno']

        if 'date' in data:
            # ✅ CONVERT STRING → DATE (CRITICAL FIX)
            buyer.date = datetime.strptime(
                data['date'], '%Y-%m-%d'
            ).date()

        if 'guid' in data:
            buyer.guid = data['guid']

        if 'refresh' in data:
            buyer.refresh = data['refresh']

        # ✅ Force DB save
        buyer.save(using='testing')

        return JsonResponse({
            'message': 'Buyer updated successfully',
            'buyerid': buyer.buyerid
        }, status=200)

    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)




import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import connections, transaction
from django.core.exceptions import ObjectDoesNotExist
from .models import TOrder  # Ensure this path matches your app structure

@csrf_exempt
def create_torder(request):
    """
    API to create a new TOrder record via POST.
    Accepts: application/json
    """
    if request.method != 'POST':
        return HttpResponse(status=405)  # Method Not Allowed

    try:
        # 1. Decode and parse JSON body
        # request.body is bytes; json.loads handles this automatically in modern Python
        data = json.loads(request.body)

        # 2. Basic Validation: Ensure required fields are present
        required_fields = ['orderno',  'buyerid_id']
        for field in required_fields:
            if field not in data or data[field] is None:
                return JsonResponse({'error': f'Missing or null required field: {field}'}, status=400)

        # 3. Create and Save the Instance
        # Using atomic transaction to ensure database integrity if using 'testing' alias
        with transaction.atomic(using='testing'):
            order = TOrder(
                orderno=data.get('orderno'),
                fabname=data.get('fabname'),
                buyerid_id=data.get('buyerid_id'),  # Must be an integer ID
                mcategory=data.get('mcategory'),
                date=data.get('date'),
                guid=data.get('guid')
            )
            
            # Save to the specific 'testing' database defined in settings.py
            # If 'testing' database is not configured, this will raise a ConnectionDoesNotExist error
            order.save(using='testing')

        # 4. Success Response
        return JsonResponse({
            'status': 'success',
            'message': 'Order created successfully',
            'id': order.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON format. Check your syntax.'}, status=400)
    
    except ObjectDoesNotExist:
        return JsonResponse({'error': 'The provided buyerid_id does not exist.'}, status=400)
    
    except Exception as e:
        # Returns the specific error message to help you debug during development
        return JsonResponse({
            'error': 'Internal Server Error',
            'details': str(e)
        }, status=500)
              
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TOrder  # Ensure TOrder is imported

@csrf_exempt
def update_torder(request, order_id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)

            try:
                # Fetch existing order from 'testing' database
                order = TOrder.objects.using('testing').get(id=order_id)
            except TOrder.DoesNotExist:
                return JsonResponse({'error': 'Order not found'}, status=404)

            # Update fields if they exist in the JSON data
            if 'orderno' in data:
                order.orderno = data['orderno']
            if 'fabname' in data:
                order.fabname = data['fabname']
            if 'buyerid_id' in data:
                # Update Foreign Key using the ID directly
                order.buyerid_id = data['buyerid_id']
            if 'mcategory' in data:
                order.mcategory = data['mcategory']
            if 'date' in data:
                order.date = data['date']
            if 'guid' in data:
                order.guid = data['guid']
            
            # Save changes back to the 'testing' database
            order.save(using='testing')

            return JsonResponse({
                'message': f'Order {order_id} updated successfully', 
                'id': order.id
            })

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return HttpResponse(status=405)
    


from collections import defaultdict
from django.http import JsonResponse

def grid_api_11(request):

    # ----------------------------------------------------
    # 1. LOAD GRID 1 (OrdOrderOms)
    # ----------------------------------------------------
    grid1 = list(
        OrdOrderOms.objects.using('demo1')
        .filter(printing='R' , abc='a')
        .values(
            'slno',
            'jobno_oms',
            'punit_sh',
            'abc',
            'merch',
            'director_sample_order',
            'quality_controller',
            'printing',
            'Emb',
            'order_follow_up',
            'final_year_delivery',
            'mainimagepath',
            'finaldelvdate'
        )
    )
    
    for obj in grid1:
        raw_path = obj['mainimagepath'] if obj.get('mainimagepath') else None
        if raw_path:
            filename = raw_path.split('\\')[-1]
            obj['mainimagepath'] = f"http://127.0.0.1:8000/all_image/{filename}"
        else:
            obj['mainimagepath'] = ""

    df = pd.DataFrame.from_records(grid1)
    # ✅ Correct lookup using jobno_oms
    grid1_lookup = {row['jobno_oms']: row for row in grid1}

    # ----------------------------------------------------
    # 2. LOAD GRID 2 (PrintNew)
    # ----------------------------------------------------
    grid2_all = list(
        PrintNew.objects.using('demo1')
        .values(
            'jobno_joint',
            'top_bottom',
            'print_description',
            'clrcomb',
            'print_type',
            'prnfile1',
            'prnfile2',
             'img_fpath',
            'print_screen_1',
            'print_screen_2',
            'print_screen_3',
            'print_size_details',
            'print_img_pen',
            'rgb',
            'inside_outside_print_emb'
        )
    )

    for obj in grid2_all:
        raw_path = obj.get('prnfile1')
        if raw_path:

            relative = raw_path.replace(r'\\10.1.21.11\d\Order_Images', '').lstrip('\\')

            relative_url = relative.replace('\\', '/')
           
            encoded_url = urllib.parse.quote(relative_url)
           
            obj['prnfile1'] = f"http://127.0.0.1:8000/order_image/{encoded_url}"
        else:
            obj['prnfile1'] = ""

    df = pd.DataFrame.from_records(grid2_all)
    # ----------------------------------------------------
    # 3. GROUP GRID 2 DATA UNDER GRID 1
    # ----------------------------------------------------
    grouped_details = defaultdict(list)

    for d in grid2_all:
        key = d['jobno_joint']   # must match jobno_oms
        grid1_row = grid1_lookup.get(key, {})

        grouped_details[key].append({
            "jobno": d["jobno_joint"],
            "punit_sh": grid1_row.get("punit_sh", ""),   # ✅ NOW SHOWS
            "print_description": d["print_description"],
            "print_type": d["print_type"],
            "color_combination": d["clrcomb"],
            "inside_outside": d["print_size_details"],
            "top_bottom": d["top_bottom"],
            "print_image": d["prnfile1"],
            "print_image1": d["prnfile2"],
            "img_fpath": d["img_fpath"],
            "rgb": d["rgb"],
            "print_screen_1": d["print_screen_1"],
            "print_screen_2": d["print_screen_2"],
            "print_screen_3": d["print_screen_3"],
            
        })

    # ----------------------------------------------------
    # 4. FINAL RESPONSE FORMAT
    # ----------------------------------------------------
    result = []

    for row in grid1:
        key = row['jobno_oms']

        result.append({
            "id": row["slno"],
            "jobno": row["jobno_oms"],
            "director": row["mainimagepath"],
            "quality_controller": row["merch"],
            "abc": row["abc"],
            "Printing": row["printing"],
            "Emb": row["Emb"],
            "order_follow_up": row["order_follow_up"],
            "final_year": row["final_year_delivery"],
            "final_delivery_date": row["finaldelvdate"],
            "details": grouped_details.get(key, [])
        })

    return JsonResponse(result, safe=False)


        
        
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.dateparse import parse_date
from .models import TBuyer,Gateinward

@csrf_exempt
def create_buyer(request):
    if request.method == 'POST':
        try:
            # Manually parse the JSON data from the request body
            data = json.loads(request.body)

            # Manually extract and validate data
            buyer_id = data.get('buyerid')
            buyer_name = data.get('buyername')
            order_no = data.get('orderno')
            date_str = data.get('date')
            guid = data.get('guid')
            refresh = data.get('refresh')

            # Basic validation
            if not buyer_id:
                return JsonResponse({'error': 'buyerid is required.'}, status=400)

            # Parse date string to a Python date object
            parsed_date = parse_date(date_str) if date_str else None
            if date_str and not parsed_date:
                 return JsonResponse({'error': 'Invalid date format. Use YYYY-MM-DD.'}, status=400)

            # Create and save the model instance
            buyer = TBuyer.objects.using('testing').create(
                buyerid=buyer_id,
                buyername=buyer_name,
                orderno=order_no,
                date=parsed_date,
                guid=guid,
                refresh=refresh,
            )

            # Return a success JSON response
            return JsonResponse({
                'message': 'Buyer created successfully',
                'buyer_id': buyer.buyerid,
                'buyer_name': buyer.buyername
            }, status=201)

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format.'}, status=400)
        except Exception as e:
            # Handle other potential errors like database issues
            return JsonResponse({'error': str(e)}, status=500)

    else:
        return JsonResponse({'error': 'Only POST method is allowed.'}, status=405)



import json
from datetime import datetime
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TBuyer

@csrf_exempt
def update_buyer(request, buyerid):
    if request.method != 'PUT':
        return HttpResponse(status=405)

    try:
        # ✅ Parse JSON safely
        data = json.loads(request.body.decode('utf-8'))

        # ✅ Fetch from correct DB
        try:
            buyer = TBuyer.objects.using('testing').get(buyerid=buyerid)
        except TBuyer.DoesNotExist:
            return JsonResponse({'error': 'Buyer not found'}, status=404)

        # ✅ Update fields safely
        if 'buyername' in data:
            buyer.buyername = data['buyername']

        if 'orderno' in data:
            buyer.orderno = data['orderno']

        if 'date' in data:
            # ✅ CONVERT STRING → DATE (CRITICAL FIX)
            buyer.date = datetime.strptime(
                data['date'], '%Y-%m-%d'
            ).date()

        if 'guid' in data:
            buyer.guid = data['guid']

        if 'refresh' in data:
            buyer.refresh = data['refresh']

        # ✅ Force DB save
        buyer.save(using='testing')

        return JsonResponse({
            'message': 'Buyer updated successfully',
            'buyerid': buyer.buyerid
        }, status=200)

    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import connections, transaction
from django.core.exceptions import ObjectDoesNotExist
from .models import TOrder  # Ensure this path matches your app structure

@csrf_exempt
def create_torder(request):

    if request.method != 'POST':
        return HttpResponse(status=405)  # Method Not Allowed

    try:
        data = json.loads(request.body)

        # 2. Basic Validation: Ensure required fields are present
        required_fields = ['orderno', 'fabname', 'buyerid_id']
        for field in required_fields:
            if field not in data or data[field] is None:
                return JsonResponse({'error': f'Missing or null required field: {field}'}, status=400)

        # 3. Create and Save the Instance
        # Using atomic transaction to ensure database integrity if using 'testing' alias
        with transaction.atomic(using='testing'):
            order = TOrder(
                orderno=data.get('orderno'),
                fabname=data.get('fabname'),
                buyerid_id=data.get('buyerid_id'),  # Must be an integer ID
                mcategory=data.get('mcategory'),
                date=data.get('date'),
                guid=data.get('guid')
            )
            
            # Save to the specific 'testing' database defined in settings.py
            # If 'testing' database is not configured, this will raise a ConnectionDoesNotExist error
            order.save(using='testing')

        # 4. Success Response
        return JsonResponse({
            'status': 'success',
            'message': 'Order created successfully',
            'id': order.id
        }, status=201)

    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON format. Check your syntax.'}, status=400)
    
    except ObjectDoesNotExist:
        return JsonResponse({'error': 'The provided buyerid_id does not exist.'}, status=400)
    
    except Exception as e:
        # Returns the specific error message to help you debug during development
        return JsonResponse({
            'error': 'Internal Server Error',
            'details': str(e)
        }, status=500)
              
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import TOrder  # Ensure TOrder is imported

@csrf_exempt
def update_torder(request, order_id):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body)

            try:
                # Fetch existing order from 'testing' database
                order = TOrder.objects.using('testing').get(id=order_id)
            except TOrder.DoesNotExist:
                return JsonResponse({'error': 'Order not found'}, status=404)

            # Update fields if they exist in the JSON data
            if 'orderno' in data:
                order.orderno = data['orderno']
            if 'fabname' in data:
                order.fabname = data['fabname']
            if 'buyerid_id' in data:
                # Update Foreign Key using the ID directly
                order.buyerid_id = data['buyerid_id']
            if 'mcategory' in data:
                order.mcategory = data['mcategory']
            if 'date' in data:
                order.date = data['date']
            if 'guid' in data:
                order.guid = data['guid']
            
            # Save changes back to the 'testing' database
            order.save(using='testing')

            return JsonResponse({
                'message': f'Order {order_id} updated successfully', 
                'id': order.id
            })

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    else:
        return HttpResponse(status=405)
    




from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.core.exceptions import ValidationError
from datetime import datetime

@require_http_methods(["GET"])
def order_panda1(request):

    orders_queryset = OrdOrderOms.objects.using('demo1').all()

    # ---------------------------
    # Multi-column Sorting
    # ---------------------------
    ALLOWED_SORT_FIELDS = {
        'slno',
        'jobno_oms',
        'stylename',
        'buyer',
        'quantity',
        'production_unit',
        'shipment_complete',
    }

    sort_param = request.GET.get('sort')  # buyer,-quantity

    if sort_param:
        sort_fields = []
        for field in sort_param.split(','):
            field_name = field.lstrip('-')
            if field_name in ALLOWED_SORT_FIELDS:
                sort_fields.append(field)

        if sort_fields:
            orders_queryset = orders_queryset.order_by(*sort_fields)

    orders_count = orders_queryset.count()

    # ---------------------------
    # Pagination
    # ---------------------------
    page = request.GET.get('page', 1)
    page_size_str = request.GET.get('page_size', 120)

    try:
        page_size = min(max(int(page_size_str), 1), 100)
    except (ValueError, TypeError):
        page_size = 20

    paginator = Paginator(orders_queryset, page_size)

    try:
        orders_page = paginator.page(page)
    except PageNotAnInteger:
        orders_page = paginator.page(1)
    except EmptyPage:
        orders_page = paginator.page(paginator.num_pages)

    results = [{
        'slno': order.slno,
        'jobno_oms': order.jobno_oms,
        'stylename': order.stylename,
        'styledesc': order.styledesc,
        'buyer': order.buyer,
        'quantity': order.quantity,
        'uom': order.uom,
        'production_unit': order.production_unit,
        'shipment_complete': order.shipment_complete,
        'quality_controller': order.quality_controller,
        'merch': order.merch,
    } for order in orders_page.object_list]

    return JsonResponse({
        'count': orders_count,
        'page': orders_page.number,
        'page_size': page_size,
        'total_pages': paginator.num_pages,
        'has_next': orders_page.has_next(),
        'has_previous': orders_page.has_previous(),
        'sorting': sort_param,
        'results': results
    })


###################################### # Roll Checking API   ####################################


def coraroll(request):
   data = list(Corarlck1.objects.using('testing').values())
   return JsonResponse(data, safe=False)

import json
from django.http import JsonResponse
from django.views import View
from django.utils.dateparse import parse_date
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .models import Corarlck1


@method_decorator(csrf_exempt, name='dispatch')
class Corarlck1APIView(View):

    def get(self, request, rlno):
        try:
            obj = Corarlck1.objects.using('testing').get(rlno=rlno)
        except Corarlck1.DoesNotExist:
            return JsonResponse({"error": "rollno not found"}, status=404)

        data = {
            "rlno": obj.rlno,
            "dt": obj.dt,
            "hole": obj.hole,
            "setoff": obj.setoff,
            "needle_line": obj.needle_line,
            "oil_line": obj.oil_line,
            "oil_drops": obj.oil_drops,
            "remark": obj.remark,
            "poovari": obj.poovari,
            "yarn_mistake": obj.yarn_mistake,
            "lycra_cut": obj.lycra_cut,
            "yarn_uneven": obj.yarn_uneven,
            "neps": obj.neps,
            "empid": obj.empid,
            "timer": obj.timer,
            "dia": obj.dia,
            "na_holes": obj.na_holes,
            "m12": obj.m12,
            "loop_len": obj.loop_len,
            "image": obj.image,
            "submit": obj.submit
        }

        return JsonResponse(data, status=200)

    def post(self, request):
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        rlno = data.get("rlno")
        if not rlno:
            return JsonResponse({"error": "rlno is required"}, status=400)

        if Corarlck1.objects.using('testing').filter(rlno=rlno).exists():
            return JsonResponse(
                {"error": "rollno already exists. Use PUT to update."},
                status=400
            )

        obj = Corarlck1.objects.using('testing').create(
            rlno=rlno,
            dt=parse_date(data.get("dt")),
            hole=data.get("hole"),
            setoff=data.get("setoff"),
            needle_line=data.get("needle_line"),
            oil_line=data.get("oil_line"),
            oil_drops=data.get("oil_drops"),
            remark=data.get("remark"),
            poovari=data.get("poovari"),
            yarn_mistake=data.get("yarn_mistake"),
            lycra_cut=data.get("lycra_cut"),
            yarn_uneven=data.get("yarn_uneven"),
            neps=data.get("neps"),
            empid=data.get("empid"),
            timer=data.get("timer"),
            dia=data.get("dia"),
            na_holes=data.get("na_holes"),
            m12=data.get("m12"),
            loop_len=data.get("loop_len"),
            image=data.get("image"),
            submit=data.get("submit")
        )

        return JsonResponse(
            {"message": "Created successfully", "rollno": obj.rlno},
            status=201
        )

    def put(self, request, rlno):
        try:
            obj = Corarlck1.objects.using('testing').get(rlno=rlno)
        except Corarlck1.DoesNotExist:
            return JsonResponse({"error": "rollno not found"}, status=404)

        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON"}, status=400)

        fields = [
            "hole", "setoff", "needle_line", "oil_line", "oil_drops",
            "remark", "poovari", "yarn_mistake", "lycra_cut",
            "yarn_uneven", "neps", "empid", "timer",
            "dia", "na_holes", "m12", "loop_len", "image", "submit",
        ]

        for field in fields:
            if field in data:
                setattr(obj, field, data[field])

        if "dt" in data:
            obj.dt = parse_date(data["dt"])

        obj.save(using='testing')

        return JsonResponse(
            {"message": "Updated successfully", "rollno": rlno},
            status=200
        )

#image upload
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.conf import settings
import os

@csrf_exempt
def upload_roll_image(request):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    file = request.FILES.get("image")
    rlno = request.POST.get("rlno")

    if not file or not rlno:
        return JsonResponse({"error": "image and rlno required"}, status=400)

    folder = os.path.join(settings.MEDIA_ROOT, "inspection")
    os.makedirs(folder, exist_ok=True)

    filename = f"{rlno}_{file.name}"
    filepath = os.path.join(folder, filename)

    with open(filepath, "wb+") as dest:
        for chunk in file.chunks():
            dest.write(chunk)

    image_path = f"/media/inspection/{filename}"

    return JsonResponse({"image": image_path}, status=200)


