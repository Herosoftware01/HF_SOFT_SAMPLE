# welcome/models.py
from django.contrib.auth.models import User
from django.db import models

class UserPermission(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    can_access_admin = models.BooleanField(default=False)
    apps = models.BooleanField(default=False)
    production = models.BooleanField(default=False)
    hr = models.BooleanField(default=False)
    mdsir = models.BooleanField(default=False)
    merch = models.BooleanField(default=False)
    cmt = models.BooleanField(default=False)
    ie = models.BooleanField(default=False)
    fabric = models.BooleanField(default=False)
    finance = models.BooleanField(default=False)
    cutting = models.BooleanField(default=False)
    unit = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Permissions for {self.user.username}"

class AgGrid_table_Permission(models.Model):
    id = models.IntegerField(primary_key=True)
    user_id =models.IntegerField()
    grid_name = models.CharField(max_length=100)
    grid_key = models.CharField(max_length=100, blank=True, null=True)
    grid_history = models.DateTimeField()
    column_state = models.JSONField()  # Use JSONField (Django 3.1+)

    def get_column_state(self):
        """Ensure the column_state is always returned as a Python dict."""
        if isinstance(self.column_state, str):
            try:
                return json.loads(self.column_state)
            except json.JSONDecodeError:
                return {}
        return self.column_state or {}

class VueOverall1(models.Model):
    o_ordqty = models.IntegerField(blank=True, null=True)
    o_merch = models.CharField(max_length=35, blank=True, null=True)
    Image = models.CharField(max_length=82, blank=True, null=True,db_column='filnam')
    unit = models.CharField(max_length=50)
    jobno = models.CharField(max_length=50,primary_key=True)
    topbottom_des = models.CharField(db_column='TopBottom_des', max_length=50, blank=True, null=True)  # Field name made lowercase.
    clr = models.CharField(max_length=50, blank=True, null=True)
    bc = models.IntegerField(blank=True, null=True)
    sew = models.IntegerField(blank=True, null=True)
    tc = models.IntegerField(blank=True, null=True)
    fc = models.IntegerField(blank=True, null=True)
    ir = models.IntegerField(blank=True, null=True)
    pac = models.IntegerField(blank=True, null=True)
    o_buyer = models.CharField(db_column='o_Buyer', max_length=40, blank=True, null=True)  # Field name made lowercase.
    stylename = models.CharField(db_column='StyleName', max_length=50)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'vue_overall1'


class OrdOrderOms(models.Model):
    fdt = models.DateTimeField(db_column='FDt', blank=True, null=True)  # Field name made lowercase.
    slno = models.BigIntegerField(blank=True, null=True)
    insdatenew = models.CharField(db_column='insdateNew', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    jobno_oms = models.CharField(db_column='Jobno Oms', max_length=50,primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    # printing = models.CharField(db_column='Printing', max_length=750, blank=True, null=True)  # Field name made lowercase.
    mpyear = models.SmallIntegerField()
    number_01_printing = models.CharField(db_column='01_Printing', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed because it wasn't a valid Python identifier.
    number_03_emb = models.CharField(db_column='03_Emb', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed because it wasn't a valid Python identifier.
    mpdate = models.DateTimeField(blank=True, null=True)
    refno = models.CharField(max_length=50, blank=True, null=True)
    stylename = models.CharField(max_length=50)
    styledesc = models.CharField(max_length=2000, blank=True, null=True)
    season = models.CharField(db_column='Season', max_length=35, blank=True, null=True)  # Field name made lowercase.
    jobnoomsnew = models.CharField(db_column='JobnoOmsnew', max_length=50, blank=True, null=True)  # Field name made lowercase.
    mainimagepath = models.CharField(max_length=511, blank=True, null=True)
    ordimg1_pen = models.CharField(db_column='OrdImg1_Pen', max_length=9)  # Field name made lowercase.
    seasonyear = models.SmallIntegerField(db_column='SeasonYear', blank=True, null=True)  # Field name made lowercase.
    styleid = models.IntegerField()
    final_delivery_date = models.CharField(db_column='Final delivery date', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    finaldelvdate1 = models.DateTimeField(blank=True, null=True)
    year = models.CharField(db_column='Year', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    final_year_delivery = models.CharField(db_column='Final Year delivery', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    final_year_delivery1 = models.CharField(db_column='Final Year delivery1', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ddays = models.IntegerField(blank=True, null=True)
    fdays = models.IntegerField(db_column='Fdays', blank=True, null=True)  # Field name made lowercase.
    insdays = models.IntegerField(blank=True, null=True)
    finaldelvdate = models.CharField(db_column='FinalDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    ourdeldate = models.CharField(db_column='Ourdeldate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    date = models.CharField(db_column='Date', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    ourdelvdate = models.CharField(db_column='OurDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    podate = models.CharField(db_column='PODate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    vessel_dt = models.CharField(max_length=4000, blank=True, null=True)
    vessel_yr = models.CharField(max_length=4000, blank=True, null=True)
    pono = models.CharField(db_column='PONo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    shipmentcompleted = models.SmallIntegerField(db_column='ShipmentCompleted')  # Field name made lowercase.
    reference = models.CharField(max_length=2100, blank=True, null=True)
    no = models.CharField(db_column='No', max_length=50)  # Field name made lowercase.
    company_name = models.CharField(max_length=50, blank=True, null=True)
    mer_un = models.CharField(max_length=71, blank=True, null=True)
    image_order = models.CharField(db_column='Image Order', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    abc = models.CharField(db_column='ABC', max_length=1, blank=True, null=True)  # Field name made lowercase.
    order_follow_up = models.CharField(db_column='Order_Follow_up', max_length=35)  # Field name made lowercase.
    quality_controller = models.CharField(db_column='Quality Controller', max_length=35)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    buyer_sh = models.CharField(db_column='Buyer_sh', max_length=10, blank=True, null=True)  # Field name made lowercase.
    buyer1 = models.CharField(db_column='Buyer1', max_length=3)  # Field name made lowercase.
    punit_sh = models.CharField(db_column='PUnit_sh', max_length=6, blank=True, null=True)  # Field name made lowercase.
    insdateyear = models.CharField(db_column='insdateYear', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    insdate = models.CharField(db_column='Insdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity', blank=True, null=True)  # Field name made lowercase.
    production_unit1 = models.CharField(db_column='Production_unit1', max_length=6, blank=True, null=True)  # Field name made lowercase.
    styleno = models.CharField(db_column='StyleNo', max_length=35, blank=True, null=True)  # Field name made lowercase.
    buyer = models.CharField(db_column='Buyer', max_length=15, blank=True, null=True)  # Field name made lowercase.
    merch = models.CharField(max_length=35, blank=True, null=True)
    u46 = models.CharField(max_length=750, blank=True, null=True)
    u7 = models.CharField(max_length=750, blank=True, null=True)
    u141 = models.CharField(max_length=750, blank=True, null=True)
    u125 = models.CharField(max_length=750, blank=True, null=True)
    u45 = models.CharField(max_length=750, blank=True, null=True)
    u36 = models.CharField(max_length=750, blank=True, null=True)
    u31 = models.CharField(max_length=750, blank=True, null=True)
    u5 = models.CharField(max_length=750, blank=True, null=True)
    u14 = models.CharField(max_length=750, blank=True, null=True)
    u8 = models.CharField(max_length=750, blank=True, null=True)
    u25 = models.CharField(max_length=750, blank=True, null=True)
    actdaten = models.DateTimeField(db_column='actdateN', blank=True, null=True)  # Field name made lowercase.
    actdate = models.CharField(db_column='Actdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    actyeardate = models.CharField(db_column='Actyeardate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    con_actdate = models.CharField(db_column='Con_Actdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    uom = models.CharField(db_column='UOM', max_length=5, blank=True, null=True)  # Field name made lowercase.
    production_unit = models.CharField(db_column='Production_unit', max_length=35, blank=True, null=True)  # Field name made lowercase.
    director_sample_order = models.CharField(db_column='Director_Sample_Order', max_length=6)  # Field name made lowercase.
    z_o_ordfol_qualitycon = models.CharField(db_column='Z_O_Ordfol_Qualitycon', max_length=72, blank=True, null=True)  # Field name made lowercase.
    con_ordno_mer_buy = models.CharField(db_column='Con_ordno_mer_buy', max_length=95, blank=True, null=True)  # Field name made lowercase.
    con_ord_un_buy_mer_sty_qty = models.CharField(db_column='Con_ord_un_buy_mer_sty_Qty', max_length=173, blank=True, null=True)  # Field name made lowercase.
    z_o_dd_ord_findt_buy_mer_qty = models.CharField(db_column='Z_O_DD_Ord_Findt_Buy_mer_Qty', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    z_o_yy_findt_dir_sty_uom_pty = models.CharField(db_column='Z_O_yy_Findt_dir_sty_uom_pty', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    con_str_sty_uom_prodty = models.CharField(db_column='Con_Str_Sty_UOM_Prodty', max_length=22, blank=True, null=True)  # Field name made lowercase.
    con_findt_ordno_dir_un_buy_uom_qty_mer = models.CharField(db_column='Con_Findt_ordno_dir_un_Buy_Uom_Qty_mer', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    category = models.CharField(max_length=35, blank=True, null=True)
    production_type_inside_outside = models.CharField(db_column='Production_type_Inside_Outside', max_length=7, blank=True, null=True)  # Field name made lowercase.
    shipment_complete = models.CharField(db_column='Shipment_complete', max_length=9, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ord_Order_Oms'



class Memployees(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    companyid = models.IntegerField(db_column='CompanyID')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=35, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    address1 = models.CharField(db_column='Address1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address2 = models.CharField(db_column='Address2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address3 = models.CharField(db_column='Address3', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.CharField(db_column='City', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pin = models.CharField(db_column='Pin', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    sex = models.SmallIntegerField(db_column='Sex')  # Field name made lowercase.
    maritalstatus = models.SmallIntegerField(db_column='MaritalStatus')  # Field name made lowercase.
    dob = models.DateTimeField(db_column='DOB', blank=True, null=True)  # Field name made lowercase.
    doj = models.DateTimeField(db_column='DOJ')  # Field name made lowercase.
    dod = models.DateTimeField(db_column='DOD', blank=True, null=True)  # Field name made lowercase.
    employeegroupid = models.IntegerField(db_column='EmployeeGroupID', blank=True, null=True)  # Field name made lowercase.
    departmentid = models.IntegerField(db_column='DepartmentID')  # Field name made lowercase.
    designationid = models.IntegerField(db_column='DesignationID')  # Field name made lowercase.
    loginpassword = models.CharField(db_column='LoginPassword', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    issupervisor = models.SmallIntegerField(db_column='IsSuperVisor', blank=True, null=True)  # Field name made lowercase.
    islogin = models.SmallIntegerField(db_column='IsLogin', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mobile = models.CharField(db_column='Mobile', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    memployeegroupid = models.SmallIntegerField(db_column='mEmployeeGroupID', blank=True, null=True)  # Field name made lowercase.
    loginpassword2 = models.TextField(db_column='LoginPassWord2', blank=True, null=True)  # Field name made lowercase. This field type is a guess.
    supplierinchargeid = models.IntegerField(db_column='SupplierInchargeID', blank=True, null=True)  # Field name made lowercase.
    emailpassword = models.CharField(db_column='EmailPassword', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'mEmployees'
        unique_together = (('companyid', 'name'),)
class EmpAttendanceFact(models.Model):
    code_emb_attendance_fact = models.IntegerField(db_column='Code Emb Attendance Fact', primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    date = models.DateTimeField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=100, blank=True, null=True)
    intime = models.DateTimeField(blank=True, null=True)
    outtime = models.DateTimeField(blank=True, null=True)
    emppic = models.CharField(db_column='Emppic', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    img = models.CharField(max_length=53, blank=True, null=True)
    con_code_name_in_out = models.CharField(db_column='Con_Code_name_in_out', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    rel_code_name = models.CharField(db_column='Rel_code_name', max_length=112, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Emp_Attendance_Fact'

class OrdMaterialplanPen(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50,primary_key=True)  # Field name made lowercase.
    date = models.DateTimeField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=7)  # Field name made lowercase.
    days = models.CharField(db_column='Days', max_length=30, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ord_MaterialPlan_pen'



class OrdStk(models.Model):
    trstype = models.CharField(db_column='Trstype', max_length=6)  # Field name made lowercase.
    total = models.IntegerField(db_column='Total', blank=True, null=True)  # Field name made lowercase.
    unit = models.CharField(db_column='Unit', max_length=50)  # Field name made lowercase.
    jobno = models.CharField(db_column='Jobno', max_length=50,primary_key=True)  # Field name made lowercase.
    tb = models.CharField(db_column='Tb', max_length=50)  # Field name made lowercase.
    clr = models.CharField(max_length=50)
    bc = models.IntegerField()
    sew = models.IntegerField()
    che = models.IntegerField()
    irn = models.IntegerField()
    pack = models.IntegerField()
    oth = models.IntegerField()
    mist = models.IntegerField()
    trstype_all = models.CharField(max_length=80, blank=True, null=True)
    deldt = models.DateTimeField(db_column='DelDt')  # Field name made lowercase.
    merch = models.CharField(db_column='MERCH', max_length=10, blank=True, null=True)  # Field name made lowercase.
    ip = models.CharField(max_length=50)
    orderimage = models.CharField(db_column='OrderImage', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    tbimage = models.CharField(db_column='TBImage', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    director_sample_order = models.CharField(db_column='Director_Sample_Order', max_length=6, blank=True, null=True)  # Field name made lowercase.
    finaldelvdate = models.CharField(db_column='FinalDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    final_year_delivery = models.CharField(db_column='Final Year delivery', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    insdatenew = models.CharField(db_column='insdateNew', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    c = models.IntegerField(db_column='C')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ord_stk'


class GeneralDeliveryReport(models.Model):
    lz_no = models.IntegerField(db_column='LZ_No',primary_key=True)  # Field name made lowercase.
    le_date = models.DateTimeField(db_column='LE_Date')  # Field name made lowercase.
    uom = models.CharField(db_column='Uom', max_length=25, blank=True, null=True)  # Field name made lowercase.
    lz_reference = models.CharField(db_column='LZ_Reference', max_length=20, blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(max_length=13, blank=True, null=True)
    lz_delivery_to = models.CharField(db_column='LZ_Delivery To', max_length=9, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_name = models.CharField(db_column='LZ_Name', max_length=50, blank=True, null=True)  # Field name made lowercase.
    lz_party_ref_no = models.CharField(db_column='LZ_Party Ref No', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_vehicle_no = models.CharField(db_column='LZ_Vehicle No', max_length=16, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_incharge = models.CharField(db_column='LZ_Incharge', max_length=35, blank=True, null=True)  # Field name made lowercase.
    rf_tot_qty = models.DecimalField(db_column='RF_Tot Qty', max_digits=18, decimal_places=4)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_department = models.CharField(db_column='LZ_Department', max_length=50, blank=True, null=True)  # Field name made lowercase.
    lz_completed = models.SmallIntegerField(db_column='LZ_Completed', blank=True, null=True)  # Field name made lowercase.
    sl = models.IntegerField(db_column='Sl', blank=True, null=True)  # Field name made lowercase.
    inwdate = models.DateField(db_column='InwDate', blank=True, null=True)  # Field name made lowercase.
    inwdcno = models.CharField(db_column='InwDcNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    qtyreceived = models.IntegerField(db_column='QtyReceived', blank=True, null=True)  # Field name made lowercase.
    ourdcno = models.CharField(db_column='OurDcNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    party = models.CharField(db_column='Party', max_length=50, blank=True, null=True)  # Field name made lowercase.
    verified = models.CharField(db_column='Verified', max_length=50, blank=True, null=True)  # Field name made lowercase.
    inw_date = models.CharField(db_column='Inw_Date', max_length=4000, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'General_Delivery_Report'

class FabFabricStatus(models.Model):
    jobno_fabric_status = models.CharField(db_column='Jobno Fabric Status', max_length=50, primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    sl = models.IntegerField()
    process = models.CharField(db_column='Process', max_length=35)  # Field name made lowercase.
    counts = models.CharField(db_column='Counts', max_length=35)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    mill = models.CharField(db_column='Mill', max_length=35)  # Field name made lowercase.
    supplier = models.CharField(db_column='Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    rate = models.DecimalField(db_column='Rate', max_digits=19, decimal_places=4)  # Field name made lowercase.
    pono = models.IntegerField(db_column='PONO')  # Field name made lowercase.
    req = models.DecimalField(db_column='Req', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    pokgs = models.DecimalField(max_digits=38, decimal_places=4)
    reckgs = models.DecimalField(db_column='Reckgs', max_digits=38, decimal_places=4)  # Field name made lowercase.
    trs = models.DecimalField(max_digits=38, decimal_places=4)
    balkgs = models.DecimalField(db_column='BalKgs', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=500)  # Field name made lowercase.
    status_flag = models.CharField(db_column='Status_Flag', max_length=500)  # Field name made lowercase.
    cou_fab = models.CharField(db_column='Cou_Fab', max_length=80, blank=True, null=True)  # Field name made lowercase.
    con_ord_clr_fab = models.CharField(db_column='Con_Ord_Clr_Fab', max_length=139, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fab_Fabric_Status1'
        
        
class FabYarn(models.Model):
    rate_weight = models.DecimalField(db_column='Rate_Weight', max_digits=19, decimal_places=4)  # Field name made lowercase.
    img_fpath = models.CharField(db_column='Img_Fpath', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    fabimg_pen = models.CharField(db_column='Fabimg_pen', max_length=67, blank=True, null=True)  # Field name made lowercase.
    fabty = models.CharField(db_column='Fabty', max_length=35)  # Field name made lowercase.
    supplier = models.CharField(max_length=35)
    orderno = models.CharField(max_length=50)
    clr = models.CharField(max_length=50)
    fabric = models.CharField(max_length=35)
    prs = models.CharField(max_length=35)
    kg = models.IntegerField(blank=True, null=True)
    id = models.IntegerField()
    slno = models.BigIntegerField(db_column='slno',primary_key=True)
    ty = models.IntegerField()
    hex = models.CharField(max_length=15)
    kw = models.CharField(max_length=1)
    dia = models.CharField(max_length=35, blank=True, null=True)
    mainimagepath = models.CharField(max_length=4000, blank=True, null=True)
    finaldia = models.CharField(db_column='FinalDia', max_length=70, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fab_Yarn'




class YarnPovspi(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50, primary_key=True)  # Field name made lowercase.
    hex = models.CharField(max_length=15, blank=True, null=True)
    img_fpath = models.CharField(db_column='Img_Fpath', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    supplier = models.CharField(db_column='Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    yarntype = models.CharField(db_column='YarnType', max_length=35, blank=True, null=True)  # Field name made lowercase.
    yarn = models.CharField(db_column='Yarn', max_length=35, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50)  # Field name made lowercase.
    no = models.IntegerField(db_column='No')  # Field name made lowercase.
    date = models.DateTimeField(db_column='Date')  # Field name made lowercase.
    pi_date = models.DateTimeField(db_column='[Pi.Date]', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    completed = models.SmallIntegerField(db_column='Completed')  # Field name made lowercase.
    rate = models.DecimalField(db_column='Rate', max_digits=19, decimal_places=4)  # Field name made lowercase.
    pen_days = models.IntegerField(db_column='Pen Days', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    po_qty = models.DecimalField(db_column='[Po.Qty]', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    pi_qty = models.DecimalField(db_column='[Pi.Qty]', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    bal = models.DecimalField(db_column='Bal', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    per = models.DecimalField(db_column='Per', max_digits=38, decimal_places=6, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Yarn_PovsPi'


class PrintRgbAlt(models.Model):
    jobno_joint = models.CharField(db_column='[Jobno Joint]', max_length=50,primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    prnclr = models.CharField(max_length=50, blank=True, null=True)
    prnfile1 = models.CharField(max_length=250, blank=True, null=True)
    prnfile2 = models.CharField(max_length=250, blank=True, null=True)
    jobno_print_emb = models.CharField(db_column='[Jobno Print Emb]', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    img_fpath = models.CharField(db_column='Img_Fpath', max_length=1550, blank=True, null=True)  # Field name made lowercase.
    hex = models.CharField(max_length=15, blank=True, null=True)
    imgtb1 = models.CharField(max_length=1550, blank=True, null=True)
    print_img_pen = models.CharField(db_column='Print_img_pen', max_length=13)  # Field name made lowercase.
    image_tb = models.CharField(db_column='Image_tb', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    con_fimg_grclr = models.CharField(db_column='Con_Fimg_grclr', max_length=20, blank=True, null=True)  # Field name made lowercase.
    con_jobno_print = models.CharField(db_column='Con_jobno_Print', max_length=802, blank=True, null=True)  # Field name made lowercase.
    jobno_print_new_rgb = models.CharField(db_column='Jobno_Print_New_RGB', max_length=50, blank=True, null=True)  # Field name made lowercase.
    con_jobno_prndes = models.CharField(db_column='Con_Jobno_PrnDes', max_length=102, blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr_line = models.CharField(db_column='Con_jobno_top_clr_line', max_length=200, blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr_siz_line = models.CharField(max_length=250, blank=True, null=True)
    con_inout_outsup = models.CharField(db_column='Con_InOut_Outsup', max_length=67, blank=True, null=True)  # Field name made lowercase.
    print_screen_1 = models.CharField(db_column='[Print Screen 1]', max_length=150, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_screen_2 = models.CharField(db_column='[Print Screen 2]', max_length=150, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_screen_3 = models.CharField(db_column='[Print Screen 3]', max_length=150, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    top_bottom = models.CharField(db_column='[Top Bottom]', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    clrcomb = models.CharField(max_length=100, blank=True, null=True)
    screen_number = models.IntegerField(db_column='[Screen Number]', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_type = models.CharField(db_column='[Print Type]', max_length=25, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_description = models.CharField(db_column='[Print Description]', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    individual_part_print_emb = models.CharField(db_column='[Individual Part Print Emb]', max_length=250, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colours = models.IntegerField(db_column='[Print Colours]', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_emb_ground_colour = models.CharField(db_column='[Print & Emb Ground Colour]', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    inside_outside_print_emb = models.CharField(db_column='[Inside,Outside Print Emb]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_emb_outside_supplier = models.CharField(db_column='[Print Emb Outside Supplier]', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_1 = models.CharField(db_column='[Print Colour 1]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_2 = models.CharField(db_column='[Print Colour 2]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_3 = models.CharField(db_column='[Print Colour 3]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_4 = models.CharField(db_column='[Print Colour 4]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_5 = models.CharField(db_column='[Print Colour 5]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_6 = models.CharField(db_column='[Print Colour 6]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_7 = models.CharField(db_column='[Print Colour 7]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_8 = models.CharField(db_column='[Print Colour 8]', max_length=80, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_size_details = models.CharField(db_column='[Print Size Details]', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_emb_ground_colour_rgb = models.CharField(db_column='[Print & Emb Ground Colour RGB]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    img_print = models.CharField(db_column='Img_Print', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    img_print_mmt = models.CharField(db_column='Img_Print_MMT', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr_siz = models.CharField(db_column='Con_jobno_top_clr_siz', max_length=256, blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr = models.CharField(db_column='Con_jobno_top_clr', max_length=204, blank=True, null=True)  # Field name made lowercase.
    rgb = models.CharField(db_column='RGB', max_length=15, blank=True, null=True)  # Field name made lowercase.
    print_colour_rgb_1 = models.CharField(db_column='[Print Colour RGB 1]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_2 = models.CharField(db_column='[Print Colour RGB 2]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_3 = models.CharField(db_column='[Print Colour RGB 3]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_4 = models.CharField(db_column='[Print Colour RGB 4]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_5 = models.CharField(db_column='[Print Colour RGB 5]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_6 = models.CharField(db_column='[Print Colour RGB 6]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_7 = models.CharField(db_column='[Print Colour RGB 7]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_8 = models.CharField(db_column='[Print  Colour RGB 8]', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'Print_RGB_Alt'


class AllotPen(models.Model):
    insdatenew = models.CharField(db_column='insdateNew', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    jobno_oms = models.CharField(db_column='Jobno Oms', max_length=50, primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    printing = models.CharField(db_column='Printing', max_length=750, blank=True, null=True)  # Field name made lowercase.
    jobnoomsnew = models.CharField(db_column='JobnoOmsnew', max_length=50, blank=True, null=True)  # Field name made lowercase.
    mainimagepath = models.CharField(max_length=511, blank=True, null=True)
    ordimg1_pen = models.CharField(db_column='OrdImg1_Pen', max_length=9)  # Field name made lowercase.
    styleid = models.IntegerField()
    final_delivery_date = models.CharField(db_column='Final delivery date', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    finaldelvdate1 = models.DateTimeField(blank=True, null=True)
    year = models.CharField(db_column='Year', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    final_year_delivery = models.CharField(db_column='Final Year delivery', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    final_year_delivery1 = models.CharField(db_column='Final Year delivery1', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ddays = models.IntegerField(blank=True, null=True)
    fdays = models.IntegerField(db_column='Fdays', blank=True, null=True)  # Field name made lowercase.
    insdays = models.IntegerField(blank=True, null=True)
    finaldelvdate = models.CharField(db_column='FinalDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    ourdeldate = models.CharField(db_column='Ourdeldate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    date = models.CharField(db_column='Date', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    ourdelvdate = models.CharField(db_column='OurDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    podate = models.CharField(db_column='PODate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    vessel_dt = models.CharField(max_length=4000, blank=True, null=True)
    vessel_yr = models.CharField(max_length=4000, blank=True, null=True)
    pono = models.CharField(db_column='PONo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    shipmentcompleted = models.SmallIntegerField(db_column='ShipmentCompleted')  # Field name made lowercase.
    reference = models.CharField(max_length=2100, blank=True, null=True)
    no = models.CharField(db_column='No', max_length=50)  # Field name made lowercase.
    company_name = models.CharField(max_length=50, blank=True, null=True)
    mer_un = models.CharField(max_length=71, blank=True, null=True)
    image_order = models.CharField(db_column='Image Order', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    abc = models.CharField(db_column='ABC', max_length=1, blank=True, null=True)  # Field name made lowercase.
    order_follow_up = models.CharField(db_column='Order_Follow_up', max_length=35)  # Field name made lowercase.
    quality_controller = models.CharField(db_column='Quality Controller', max_length=35)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    buyer_sh = models.CharField(db_column='Buyer_sh', max_length=10, blank=True, null=True)  # Field name made lowercase.
    punit_sh = models.CharField(db_column='PUnit_sh', max_length=6, blank=True, null=True)  # Field name made lowercase.
    insdateyear = models.CharField(db_column='insdateYear', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    insdate = models.CharField(db_column='Insdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity', blank=True, null=True)  # Field name made lowercase.
    buyer = models.CharField(db_column='Buyer', max_length=15, blank=True, null=True)  # Field name made lowercase.
    merch = models.CharField(max_length=35, blank=True, null=True)
    u46 = models.CharField(max_length=750, blank=True, null=True)
    actdaten = models.DateTimeField(db_column='actdateN', blank=True, null=True)  # Field name made lowercase.
    actdate = models.CharField(db_column='Actdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    actyeardate = models.CharField(db_column='Actyeardate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    con_actdate = models.CharField(db_column='Con_Actdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    production_unit = models.CharField(db_column='Production_unit', max_length=35, blank=True, null=True)  # Field name made lowercase.
    director_sample_order = models.CharField(db_column='Director_Sample_Order', max_length=6)  # Field name made lowercase.
    z_o_ordfol_qualitycon = models.CharField(db_column='Z_O_Ordfol_Qualitycon', max_length=72, blank=True, null=True)  # Field name made lowercase.
    con_ordno_mer_buy = models.CharField(db_column='Con_ordno_mer_buy', max_length=95, blank=True, null=True)  # Field name made lowercase.
    con_ord_un_buy_mer_sty_qty = models.CharField(db_column='Con_ord_un_buy_mer_sty_Qty', max_length=173, blank=True, null=True)  # Field name made lowercase.
    z_o_dd_ord_findt_buy_mer_qty = models.CharField(db_column='Z_O_DD_Ord_Findt_Buy_mer_Qty', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    z_o_yy_findt_dir_sty_uom_pty = models.CharField(db_column='Z_O_yy_Findt_dir_sty_uom_pty', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    con_str_sty_uom_prodty = models.CharField(db_column='Con_Str_Sty_UOM_Prodty', max_length=22, blank=True, null=True)  # Field name made lowercase.
    con_findt_ordno_dir_un_buy_uom_qty_mer = models.CharField(db_column='Con_Findt_ordno_dir_un_Buy_Uom_Qty_mer', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    production_type_inside_outside = models.CharField(db_column='Production_type_Inside_Outside', max_length=7, blank=True, null=True)  # Field name made lowercase.
    shipment_complete = models.CharField(db_column='Shipment_complete', max_length=9, blank=True, null=True)  # Field name made lowercase.
    ordno = models.CharField(db_column='OrdNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    tbimage = models.CharField(max_length=8000, blank=True, null=True)
    part = models.CharField(db_column='Part', max_length=50, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    mainimg = models.CharField(max_length=511, blank=True, null=True)
    ppic1 = models.CharField(max_length=1550, blank=True, null=True)
    imagepen = models.CharField(db_column='ImagePen', max_length=11, blank=True, null=True)  # Field name made lowercase.
    allot_pen = models.CharField(db_column='Allot_pen', max_length=11)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Allot_pen'


class PrintNew(models.Model):
    jobno_joint = models.CharField(db_column='Jobno Joint', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS',primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    prnclr = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    prnfile1 = models.CharField(max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    prnfile2 = models.CharField(max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    jobno_print_emb = models.CharField(db_column='Jobno Print Emb', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    img_fpath = models.CharField(db_column='Img_Fpath', max_length=1550, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    hex = models.CharField(max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    imgtb1 = models.CharField(max_length=1550, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    print_img_pen = models.CharField(db_column='Print_img_pen', max_length=13, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    image_tb = models.CharField(db_column='Image_tb', max_length=8000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_fimg_grclr = models.CharField(db_column='Con_Fimg_grclr', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_jobno_print = models.CharField(db_column='Con_jobno_Print', max_length=802, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    jobno_print_new_rgb = models.CharField(db_column='Jobno_Print_New_RGB', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_jobno_prndes = models.CharField(db_column='Con_Jobno_PrnDes', max_length=102, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr_line = models.CharField(db_column='Con_jobno_top_clr_line', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr_siz_line = models.CharField(max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    con_inout_outsup = models.CharField(db_column='Con_InOut_Outsup', max_length=67, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    print_screen_1 = models.CharField(db_column='Print Screen 1', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_screen_2 = models.CharField(db_column='Print Screen 2', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_screen_3 = models.CharField(db_column='Print Screen 3', max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    top_bottom = models.CharField(db_column='Top Bottom', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    clrcomb = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    screen_number = models.IntegerField(db_column='Screen Number', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_type = models.CharField(db_column='Print Type', max_length=25, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_description = models.CharField(db_column='Print Description', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    individual_part_print_emb = models.CharField(db_column='Individual Part Print Emb', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colours = models.IntegerField(db_column='Print Colours', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_emb_ground_colour = models.CharField(db_column='Print & Emb Ground Colour', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    inside_outside_print_emb = models.CharField(db_column='Inside,Outside Print Emb', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_emb_outside_supplier = models.CharField(db_column='Print Emb Outside Supplier', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_1 = models.CharField(db_column='Print Colour 1', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_2 = models.CharField(db_column='Print Colour 2', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_3 = models.CharField(db_column='Print Colour 3', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_4 = models.CharField(db_column='Print Colour 4', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_5 = models.CharField(db_column='Print Colour 5', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_6 = models.CharField(db_column='Print Colour 6', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_7 = models.CharField(db_column='Print Colour 7', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_8 = models.CharField(db_column='Print Colour 8', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_size_details = models.CharField(db_column='Print Size Details', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_emb_ground_colour_rgb = models.CharField(db_column='Print & Emb Ground Colour RGB', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    img_print = models.CharField(db_column='Img_Print', max_length=8000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    img_print_mmt = models.CharField(db_column='Img_Print_MMT', max_length=8000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr_siz = models.CharField(db_column='Con_jobno_top_clr_siz', max_length=256, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    con_jobno_top_clr = models.CharField(db_column='Con_jobno_top_clr', max_length=204, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    rgb = models.CharField(db_column='RGB', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    print_colour_rgb_1 = models.CharField(db_column='Print Colour RGB 1', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_2 = models.CharField(db_column='Print Colour RGB 2', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_3 = models.CharField(db_column='Print Colour RGB 3', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_4 = models.CharField(db_column='Print Colour RGB 4', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_5 = models.CharField(db_column='Print Colour RGB 5', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_6 = models.CharField(db_column='Print Colour RGB 6', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_7 = models.CharField(db_column='Print Colour RGB 7', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    print_colour_rgb_8 = models.CharField(db_column='Print  Colour RGB 8', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'Print_New'

class OrdSampleStatus(models.Model):
    print = models.CharField(db_column='Print', max_length=750)  # Field name made lowercase.
    emb = models.CharField(db_column='Emb', max_length=750)  # Field name made lowercase.
    img = models.CharField(max_length=82, blank=True, null=True)
    date = models.DateTimeField(db_column='DATE', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=20, blank=True, null=True)  # Field name made lowercase.
    image = models.CharField(db_column='Image', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    img1 = models.CharField(max_length=1550, blank=True, null=True)
    topbottomimg = models.CharField(db_column='TopBottomImg', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=150)  # Field name made lowercase.
    stock = models.IntegerField(db_column='Stock')  # Field name made lowercase.
    cutqty = models.IntegerField(db_column='CutQty')  # Field name made lowercase.
    active = models.CharField(db_column='Active', max_length=10, blank=True, null=True)  # Field name made lowercase.
    o_finaldelvdate = models.DateField(db_column='o_FinalDelvdate', blank=True, null=True)  # Field name made lowercase.
    jobno = models.CharField(db_column='Jobno', max_length=50,primary_key=True)  # Field name made lowercase.
    merch = models.CharField(db_column='Merch', max_length=35, blank=True, null=True)  # Field name made lowercase.
    buy = models.CharField(db_column='Buy', max_length=5, blank=True, null=True)  # Field name made lowercase.
    buyer = models.CharField(db_column='Buyer', max_length=40, blank=True, null=True)  # Field name made lowercase.
    sample_status = models.CharField(db_column='Sample Status', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    unitname = models.CharField(db_column='Unitname', max_length=50, blank=True, null=True)  # Field name made lowercase.
    topbottom_des = models.CharField(db_column='TopBottom_des', max_length=50, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    sampletype = models.CharField(db_column='Sampletype', max_length=50, blank=True, null=True)  # Field name made lowercase.
    send_dt = models.DateTimeField(db_column='SEND_DT', blank=True, null=True)  # Field name made lowercase.
    apr_dt = models.DateTimeField(db_column='APR_DT', blank=True, null=True)  # Field name made lowercase.
    rej_dt = models.DateTimeField(db_column='REJ_DT', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ord_Sample_status'



class AllotPen1(models.Model):
    insdatenew = models.CharField(db_column='insdateNew', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    jobno_oms = models.CharField(db_column='Jobno Oms', max_length=50,primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    printing = models.CharField(db_column='Printing', max_length=750, blank=True, null=True)  # Field name made lowercase.
    jobnoomsnew = models.CharField(db_column='JobnoOmsnew', max_length=50, blank=True, null=True)  # Field name made lowercase.
    mainimagepath = models.CharField(max_length=511, blank=True, null=True)
    ordimg1_pen = models.CharField(db_column='OrdImg1_Pen', max_length=9)  # Field name made lowercase.
    styleid = models.IntegerField()
    final_delivery_date = models.CharField(db_column='Final delivery date', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    finaldelvdate1 = models.DateTimeField(blank=True, null=True)
    year = models.CharField(db_column='Year', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    final_year_delivery = models.CharField(db_column='Final Year delivery', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    final_year_delivery1 = models.CharField(db_column='Final Year delivery1', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ddays = models.IntegerField(blank=True, null=True)
    fdays = models.IntegerField(db_column='Fdays', blank=True, null=True)  # Field name made lowercase.
    insdays = models.IntegerField(blank=True, null=True)
    finaldelvdate = models.CharField(db_column='FinalDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    ourdeldate = models.CharField(db_column='Ourdeldate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    date = models.CharField(db_column='Date', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    ourdelvdate = models.CharField(db_column='OurDelvDate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    podate = models.CharField(db_column='PODate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    vessel_dt = models.CharField(max_length=4000, blank=True, null=True)
    vessel_yr = models.CharField(max_length=4000, blank=True, null=True)
    pono = models.CharField(db_column='PONo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    shipmentcompleted = models.SmallIntegerField(db_column='ShipmentCompleted')  # Field name made lowercase.
    reference = models.CharField(max_length=2100, blank=True, null=True)
    no = models.CharField(db_column='No', max_length=50)  # Field name made lowercase.
    company_name = models.CharField(max_length=50, blank=True, null=True)
    mer_un = models.CharField(max_length=71, blank=True, null=True)
    image_order = models.CharField(db_column='Image Order', max_length=4000, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    abc = models.CharField(db_column='ABC', max_length=1, blank=True, null=True)  # Field name made lowercase.
    order_follow_up = models.CharField(db_column='Order_Follow_up', max_length=35)  # Field name made lowercase.
    quality_controller = models.CharField(db_column='Quality Controller', max_length=35)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    buyer_sh = models.CharField(db_column='Buyer_sh', max_length=10, blank=True, null=True)  # Field name made lowercase.
    punit_sh = models.CharField(db_column='PUnit_sh', max_length=6, blank=True, null=True)  # Field name made lowercase.
    insdateyear = models.CharField(db_column='insdateYear', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    insdate = models.CharField(db_column='Insdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity', blank=True, null=True)  # Field name made lowercase.
    buyer = models.CharField(db_column='Buyer', max_length=15, blank=True, null=True)  # Field name made lowercase.
    merch = models.CharField(max_length=35, blank=True, null=True)
    u46 = models.CharField(max_length=750, blank=True, null=True)
    actdaten = models.DateTimeField(db_column='actdateN', blank=True, null=True)  # Field name made lowercase.
    actdate = models.CharField(db_column='Actdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    actyeardate = models.CharField(db_column='Actyeardate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    con_actdate = models.CharField(db_column='Con_Actdate', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    production_unit = models.CharField(db_column='Production_unit', max_length=35, blank=True, null=True)  # Field name made lowercase.
    director_sample_order = models.CharField(db_column='Director_Sample_Order', max_length=6)  # Field name made lowercase.
    z_o_ordfol_qualitycon = models.CharField(db_column='Z_O_Ordfol_Qualitycon', max_length=72, blank=True, null=True)  # Field name made lowercase.
    con_ordno_mer_buy = models.CharField(db_column='Con_ordno_mer_buy', max_length=95, blank=True, null=True)  # Field name made lowercase.
    con_ord_un_buy_mer_sty_qty = models.CharField(db_column='Con_ord_un_buy_mer_sty_Qty', max_length=173, blank=True, null=True)  # Field name made lowercase.
    z_o_dd_ord_findt_buy_mer_qty = models.CharField(db_column='Z_O_DD_Ord_Findt_Buy_mer_Qty', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    z_o_yy_findt_dir_sty_uom_pty = models.CharField(db_column='Z_O_yy_Findt_dir_sty_uom_pty', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    con_str_sty_uom_prodty = models.CharField(db_column='Con_Str_Sty_UOM_Prodty', max_length=22, blank=True, null=True)  # Field name made lowercase.
    con_findt_ordno_dir_un_buy_uom_qty_mer = models.CharField(db_column='Con_Findt_ordno_dir_un_Buy_Uom_Qty_mer', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    production_type_inside_outside = models.CharField(db_column='Production_type_Inside_Outside', max_length=7, blank=True, null=True)  # Field name made lowercase.
    shipment_complete = models.CharField(db_column='Shipment_complete', max_length=9, blank=True, null=True)  # Field name made lowercase.
    ordno = models.CharField(db_column='OrdNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    tbimage = models.CharField(max_length=8000, blank=True, null=True)
    part = models.CharField(db_column='Part', max_length=50, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    mainimg = models.CharField(max_length=511, blank=True, null=True)
    ppic1 = models.CharField(max_length=1550, blank=True, null=True)
    imagepen = models.CharField(db_column='ImagePen', max_length=11, blank=True, null=True)  # Field name made lowercase.
    allot_pen = models.CharField(db_column='Allot_pen', max_length=11)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Allot_pen1'

class OrdSampleStatus1(models.Model):
    print = models.CharField(db_column='Print', max_length=750)  # Field name made lowercase.
    emb = models.CharField(db_column='Emb', max_length=750)  # Field name made lowercase.
    img = models.CharField(max_length=82, blank=True, null=True)
    date = models.DateTimeField(db_column='DATE', blank=True, null=True)  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=20, blank=True, null=True)  # Field name made lowercase.
    image = models.CharField(db_column='Image', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    img1 = models.CharField(max_length=1550, blank=True, null=True)
    topbottomimg = models.CharField(db_column='TopBottomImg', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    remarks = models.CharField(db_column='Remarks', max_length=150)  # Field name made lowercase.
    stock = models.IntegerField(db_column='Stock')  # Field name made lowercase.
    cutqty = models.IntegerField(db_column='CutQty')  # Field name made lowercase.
    active = models.CharField(db_column='Active', max_length=10, blank=True, null=True)  # Field name made lowercase.
    o_finaldelvdate = models.DateField(db_column='o_FinalDelvdate', blank=True, null=True)  # Field name made lowercase.
    jobno = models.CharField(db_column='Jobno', max_length=50,primary_key=True)  # Field name made lowercase.
    merch = models.CharField(db_column='Merch', max_length=35, blank=True, null=True)  # Field name made lowercase.
    buy = models.CharField(db_column='Buy', max_length=5, blank=True, null=True)  # Field name made lowercase.
    buyer = models.CharField(db_column='Buyer', max_length=40, blank=True, null=True)  # Field name made lowercase.
    sample_status = models.CharField(db_column='Sample Status', max_length=15, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    unitname = models.CharField(db_column='Unitname', max_length=50, blank=True, null=True)  # Field name made lowercase.
    topbottom_des = models.CharField(db_column='TopBottom_des', max_length=50, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    sampletype = models.CharField(db_column='Sampletype', max_length=50, blank=True, null=True)  # Field name made lowercase.
    send_dt = models.DateTimeField(db_column='SEND_DT', blank=True, null=True)  # Field name made lowercase.
    apr_dt = models.DateTimeField(db_column='APR_DT', blank=True, null=True)  # Field name made lowercase.
    rej_dt = models.DateTimeField(db_column='REJ_DT', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ord_Sample_status1'





class OrdUdfCompleteK(models.Model):
    jobno_udf_complete = models.CharField(db_column='Jobno UDF Complete', max_length=50,primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    number_001_printing = models.CharField(db_column='001 Printing', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_002_delivery = models.CharField(db_column='002 Delivery', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_003_embroidery = models.CharField(db_column='003 Embroidery', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_004_compacting = models.CharField(db_column='004 Compacting', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_005_cutting = models.CharField(db_column='005 Cutting', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_006_textile = models.CharField(db_column='006 Textile', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_007 = models.CharField(db_column='007', max_length=750, blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.
    number_008_fabric = models.CharField(db_column='008 Fabric', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_009_carton = models.CharField(db_column='009 Carton', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_010_label = models.CharField(db_column='010 Label', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_011_pr_machine = models.CharField(db_column='011 Pr Machine', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_012_pr_table = models.CharField(db_column='012 Pr Table', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_013_punching = models.CharField(db_column='013 Punching', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_014_dyeing = models.CharField(db_column='014 Dyeing', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_015_transfer = models.CharField(db_column='015 Transfer', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_016_screen = models.CharField(db_column='016 Screen', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_017_doc = models.CharField(db_column='017 Doc', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_018_rib = models.CharField(db_column='018 Rib', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_019_emb_thread = models.CharField(db_column='019 Emb Thread', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_020_yarn = models.CharField(db_column='020 Yarn', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_021_pr_dyes = models.CharField(db_column='021 Pr Dyes', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_022_draw_back = models.CharField(db_column='022 Draw back', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_023_pat_1_size = models.CharField(db_column='023 Pat 1 size', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_024_pat_all_size = models.CharField(db_column='024 Pat all Size', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_025_week = models.CharField(db_column='025 Week', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_026_order_payment = models.CharField(db_column='026 Order payment', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_027_pr_colour_app = models.CharField(db_column='027 Pr Colour App', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_028_pr_flim = models.CharField(db_column='028 Pr Flim', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_029_colour = models.CharField(db_column='029 Colour', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_030_packing_list = models.CharField(db_column='030 Packing List', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_031_inspection = models.CharField(db_column='031 Inspection', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_032_woven = models.CharField(db_column='032 Woven', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_033_carton_slip = models.CharField(db_column='033 CArton Slip', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_034_sample = models.CharField(db_column='034 Sample', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_035 = models.CharField(db_column='035', max_length=750, blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.
    number_036_fab_in = models.CharField(db_column='036 Fab In', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_037_rotary = models.CharField(db_column='037 Rotary', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_038_extra_fabric = models.CharField(db_column='038 Extra Fabric', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_039_pro_sample = models.CharField(db_column='039 Pro Sample', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_040_lab_test = models.CharField(db_column='040 Lab Test', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_041_ll = models.CharField(db_column='041 LL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_042_compacting_dia = models.CharField(db_column='042  Compacting Dia', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_043 = models.CharField(db_column='043', max_length=750, blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.
    number_044 = models.CharField(db_column='044', max_length=750, blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.
    number_045_stitching = models.CharField(db_column='045 Stitching', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_45_o = models.CharField(db_column='45-O', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_45_r = models.CharField(db_column='45-R', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_45_o_141_o = models.CharField(db_column='45-O/141-O', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_046_organic = models.CharField(db_column='046  Organic', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_047_dyeing_name = models.CharField(db_column='047  Dyeing Name', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_048_com_name = models.CharField(db_column='048   Com Name', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_049_pr_dyes = models.CharField(db_column='049   Pr Dyes', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_050_merch = models.CharField(db_column='050   Merch', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_051_eco = models.CharField(db_column='051   Eco', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_052_sample = models.CharField(db_column='052  Sample', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_053_print_shape_bit = models.CharField(db_column='053  Print Shape Bit', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_054_pr_msmt = models.CharField(db_column='054  Pr Msmt', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_055_emb_details = models.CharField(db_column='055  Emb Details', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_056_print_details = models.CharField(db_column='056  Print Details', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_057_acc_details = models.CharField(db_column='057 Acc Details', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_058_emb_msmt = models.CharField(db_column='058 Emb Msmt', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_059_emb_shape_bit = models.CharField(db_column='059  Emb Shape Bit', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_060_others = models.CharField(db_column='060 Others', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_061_dri = models.CharField(db_column='061 Dri', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_062_amma_godown = models.CharField(db_column='062 Amma Godown', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_063_amma_godown_pro = models.CharField(db_column='063 Amma Godown PRO', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_064_out_side_work = models.CharField(db_column='064 Out Side Work', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_065_label_details = models.CharField(db_column='065 Label Details', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_066_fabric_details = models.CharField(db_column='066 Fabric Details', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_067_t_dia = models.CharField(db_column='067 T Dia', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_068_v_u = models.CharField(db_column='068 V&U', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_069_bc_ac = models.CharField(db_column='069 BC-AC', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_070_pro_qty = models.CharField(db_column='070  Pro Qty', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_071_sup_cmnts = models.CharField(db_column='071 Sup Cmnts', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_072_os_pattern = models.CharField(db_column='072 OS Pattern', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_073_order = models.CharField(db_column='073 Order', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_074_use = models.CharField(db_column='074  use', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_075_e_del_date = models.CharField(db_column='075  E Del Date', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_076_p_del_date = models.CharField(db_column='076  P Del Date', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_077_d_rate = models.CharField(db_column='077 D Rate', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_078_rate = models.CharField(db_column='078 Rate', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_079_lab = models.CharField(db_column='079  Lab', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_080_emb_name = models.CharField(db_column='080 emb name', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_081_d_sample = models.CharField(db_column='081 D Sample', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_082_k_dia_f_dia = models.CharField(db_column='082 K.Dia F.Dia', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_083_c_result = models.CharField(db_column='083 C Result', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_084_doc_description = models.CharField(db_column='084  Doc Description', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_085_a = models.CharField(db_column='085 A', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_086_su_a = models.CharField(db_column='086 Su A', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_089_incharge_name = models.CharField(db_column='089 Incharge Name', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_090 = models.CharField(db_column='090', max_length=750, blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.
    number_092_copy = models.CharField(db_column='092 copy', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_093_kaja = models.CharField(db_column='093  kaja', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_094_dye_send = models.CharField(db_column='094 dye send', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_095_emb_status = models.CharField(db_column='095 Emb Status', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_096_progaram = models.CharField(db_column='096 PROGARAM', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_097_fab_pro = models.CharField(db_column='097  FAB PRO', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_098_hand_cutting = models.CharField(db_column='098  HAND CUTTING', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_099_contract_cutting = models.CharField(db_column='099  CONTRACT CUTTING', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_101_prg_ch = models.CharField(db_column='101 Prg Ch', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_102_stitch_date = models.CharField(db_column='102 Stitch Date', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_103_emb_date = models.CharField(db_column='103  Emb Date', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_104_print_date = models.CharField(db_column='104  Print Date', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_105_cutting_date = models.CharField(db_column='105  Cutting Date', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_106_merch = models.CharField(db_column='106 MERCH', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_107_viji = models.CharField(db_column='107  VIJI', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_108_mani = models.CharField(db_column='108  MANI', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_109_saba = models.CharField(db_column='109 SABA', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_110_sara = models.CharField(db_column='110 SARA', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_111_mani = models.CharField(db_column='111  MANI', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_112_saba = models.CharField(db_column='112   SABA', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_113_fb = models.CharField(db_column='113  FB', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_114_p = models.CharField(db_column='114 P', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_115_c = models.CharField(db_column='115 C', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_116_final_prog = models.CharField(db_column='116  Final Prog', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_117_cm = models.CharField(db_column='117  CM', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_118_cm_por = models.CharField(db_column='118  CM POR', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_119_dy_st = models.CharField(db_column='119  DY ST', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_120_com_st = models.CharField(db_column='120 COM ST', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_121_cd = models.CharField(db_column='121   CD', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_122_cd_st = models.CharField(db_column='122  CD ST', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_123_yarn = models.CharField(db_column='123 YARN', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_124_ne_drop = models.CharField(db_column='124  NE DROP', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_125_stock_order = models.CharField(db_column='125  STOCK ORDER', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_126_pcs_wt_chk = models.CharField(db_column='126  Pcs WT Chk', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_127_po = models.CharField(db_column='127  po', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_128_box = models.CharField(db_column='128   Box', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_129_sc = models.CharField(db_column='129  SC', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_130_ntgt = models.CharField(db_column='130  NTGT', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_131_priority = models.CharField(db_column='131  PRIORITY', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_132_lf = models.CharField(db_column='132 LF', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_133_lab_po = models.CharField(db_column='133 LAB PO', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_134_lab_dtl = models.CharField(db_column='134  LAB DTL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_135_roll_check = models.CharField(db_column='135 ROLL CHECK', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_136_fabric_reciever = models.CharField(db_column='136  FABRIC RECIEVER', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_137_pr_emb_msmt = models.CharField(db_column='137  PR EMB MSMT', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_138_yarn = models.CharField(db_column='138  YARN', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_139_cora = models.CharField(db_column='139  CORA', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_140_dyed = models.CharField(db_column='140  DYED', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_141_debit = models.CharField(db_column='141 DEBIT', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_141_r = models.CharField(db_column='141-R', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_141_o = models.CharField(db_column='141-O', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_45141 = models.CharField(db_column='45141', max_length=750, blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.
    number_142_debit_detail = models.CharField(db_column='142  DEBIT DETAIL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_143_garment = models.CharField(db_column='143  GARMENT', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_144_garment_detail = models.CharField(db_column='144   GARMENT DETAIL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_145_label = models.CharField(db_column='145  LABEL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_146_label_detail = models.CharField(db_column='146  LABEL DETAIL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_147_textile = models.CharField(db_column='147  TEXTILE', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_148_textile_detail = models.CharField(db_column='148   TEXTILE DETAIL', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_149_a_style = models.CharField(db_column='149  A style', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_150_dd_date = models.CharField(db_column='150 DD DATE', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_151_ready_fab = models.CharField(db_column='151  Ready Fab', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_152_dd_date = models.CharField(db_column='152  DD DATE', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_153_wo = models.CharField(db_column='153   WO', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_154_ex = models.CharField(db_column='154   EX', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_155_press_but = models.CharField(db_column='155   PRESS BUT', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_156_date = models.CharField(db_column='156  DATE', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_157_compacting = models.CharField(db_column='157 COMPACTING', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_158_jakka = models.CharField(db_column='158  JAKKA', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_159_pho_card = models.CharField(db_column='159  PHO CARD', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_160_in_date = models.CharField(db_column='160  IN DATE', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_161_test = models.CharField(db_column='161  TEST', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_162_sup = models.CharField(db_column='162 sup', max_length=750, blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.
    number_45_r_141_r = models.CharField(db_column='45-R/141-R', max_length=750, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it wasn't a valid Python identifier.

    class Meta:
        managed = False
        db_table = 'Ord_UDF_Complete_K'


class OrdUdf(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    styledesc = models.CharField(db_column='StyleDesc', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    itemid = models.IntegerField(db_column='ItemID')  # Field name made lowercase.
    value = models.CharField(db_column='Value', max_length=750, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ord_udf1'


class Overall(models.Model):
    o_ordqty = models.IntegerField(blank=True, null=True)
    o_buyer = models.CharField(db_column='o_Buyer', max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stylename = models.CharField(db_column='StyleName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    o_merch = models.CharField(max_length=35, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    filnam = models.CharField(max_length=82, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    unit = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')
    jobno = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS',primary_key=True)
    topbottom_des = models.CharField(db_column='TopBottom_des', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    clr = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    bc = models.IntegerField(blank=True, null=True)
    sew = models.IntegerField(blank=True, null=True)
    tc = models.IntegerField(blank=True, null=True)
    fc = models.IntegerField(blank=True, null=True)
    ir = models.IntegerField(blank=True, null=True)
    pac = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vue_overall1'



class Txorderdetstyles(models.Model):
    # companyid = models.IntegerField(db_column='CompanyID', blank=True, null=True)  # Field name made lowercase.
    companyid = models.ForeignKey(
        'welcome.OCompany',
        on_delete=models.CASCADE,
        db_column='CompanyID',
        related_name='order_details',  # lets you do buyer.order_details.all()
        blank=True,
        null=True
    )

    orderno = models.CharField(db_column='OrderNo',primary_key=True,max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    no = models.CharField(db_column='No', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    year = models.SmallIntegerField(db_column='Year')  # Field name made lowercase.
    itemno = models.SmallIntegerField(db_column='ItemNo')  # Field name made lowercase.
    date = models.DateTimeField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    ordertype = models.SmallIntegerField(db_column='OrderType', blank=True, null=True)  # Field name made lowercase.
    # customerid = models.IntegerField(db_column='CustomerID', blank=True, null=True)  # Field name made lowercase.
    customerid = models.ForeignKey(
        'welcome.Mbuyers',
        on_delete=models.CASCADE,
        db_column='CustomerID',
        related_name='order_details',  # lets you do buyer.order_details.all()
        blank=True,
        null=True
    )
    departmentid = models.IntegerField(db_column='DepartmentID', blank=True, null=True)  # Field name made lowercase.
    reference = models.CharField(db_column='Reference', max_length=2100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pono = models.CharField(db_column='PONo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    podate = models.DateTimeField(db_column='PODate', blank=True, null=True)  # Field name made lowercase.
    finaldelvdate = models.DateTimeField(db_column='FinalDelvDate', blank=True, null=True)  # Field name made lowercase.
    ourdelvdate = models.DateTimeField(db_column='OurDelvDate', blank=True, null=True)  # Field name made lowercase.
    quantity = models.DecimalField(db_column='Quantity', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    quantityactual = models.DecimalField(db_column='QuantityActual', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    quantityextra = models.DecimalField(db_column='QuantityExtra', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    uom = models.SmallIntegerField(db_column='UOM', blank=True, null=True)  # Field name made lowercase.
    pcsperpack = models.DecimalField(db_column='PcsPerPack', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    orderconfyear = models.SmallIntegerField(db_column='OrderConfYear')  # Field name made lowercase.
    orderconfno = models.SmallIntegerField(db_column='OrderConfNo')  # Field name made lowercase.
    styleid = models.IntegerField(db_column='StyleID')  # Field name made lowercase.
    stylename = models.CharField(db_column='StyleName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    styledesc = models.CharField(db_column='StyleDesc', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    categoryid = models.IntegerField(db_column='CategoryID', blank=True, null=True)  # Field name made lowercase.
    packingtype = models.SmallIntegerField(db_column='PackingType')  # Field name made lowercase.
    finalinspby = models.SmallIntegerField(db_column='FinalInspBy')  # Field name made lowercase.
    testagencyid = models.IntegerField(db_column='TestAgencyID')  # Field name made lowercase.
    measurementscale = models.SmallIntegerField(db_column='MeasurementScale')  # Field name made lowercase.
    measurementscalemp = models.SmallIntegerField(db_column='MeasurementScaleMP')  # Field name made lowercase.
    completedmc = models.SmallIntegerField(db_column='CompletedMC')  # Field name made lowercase.
    completedapl = models.SmallIntegerField(db_column='CompletedAPL')  # Field name made lowercase.
    completedacl = models.SmallIntegerField(db_column='CompletedACL')  # Field name made lowercase.
    completedlt = models.SmallIntegerField(db_column='CompletedLT')  # Field name made lowercase.
    completeddes = models.SmallIntegerField(db_column='CompletedDES')  # Field name made lowercase.
    completeddoc = models.SmallIntegerField(db_column='CompletedDOC')  # Field name made lowercase.
    completedsp = models.SmallIntegerField(db_column='CompletedSP')  # Field name made lowercase.
    quality = models.CharField(db_column='Quality', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stitching = models.CharField(db_column='Stitching', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    packing = models.CharField(db_column='Packing', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    comments = models.CharField(db_column='Comments', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isprinted = models.SmallIntegerField(db_column='IsPrinted')  # Field name made lowercase.
    isembroided = models.SmallIntegerField(db_column='IsEmbroided')  # Field name made lowercase.
    isothers = models.SmallIntegerField(db_column='IsOthers')  # Field name made lowercase.
    printinstr = models.CharField(db_column='PrintInstr', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    embroidryinstr = models.CharField(db_column='EmbroidryInstr', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    othersinstr = models.CharField(db_column='OthersInstr', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    workbookno = models.CharField(db_column='WorkBookNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    workbookno_a = models.CharField(db_column='WorkBookNo_A', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    extra = models.DecimalField(db_column='Extra', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    authorized = models.SmallIntegerField(db_column='Authorized')  # Field name made lowercase.
    mpauthorized = models.SmallIntegerField(db_column='MPAuthorized')  # Field name made lowercase.
    acceauthorized = models.SmallIntegerField(db_column='AcceAuthorized')  # Field name made lowercase.
    supplierid = models.IntegerField(db_column='SupplierID')  # Field name made lowercase.
    yarnsupplied = models.SmallIntegerField(db_column='YarnSupplied')  # Field name made lowercase.
    fabricsupplied = models.SmallIntegerField(db_column='FabricSupplied')  # Field name made lowercase.
    productiontype = models.SmallIntegerField(db_column='ProductionType')  # Field name made lowercase.
    # productionid = models.IntegerField(db_column='ProductionID')  # Field name made lowercase.

    productionid = models.ForeignKey(
        'welcome.Msuppliers',
        on_delete=models.CASCADE,
        db_column='productionid',
        related_name='order_details',  # lets you do buyer.order_details.all()
        blank=True,
        null=True
    )  # Field name made lowercase.

    merchandiserid = models.IntegerField(db_column='MerchandiserID')  # Field name made lowercase.
    qltycontrollerid = models.IntegerField(db_column='QltyControllerID')  # Field name made lowercase.
    mpyear = models.SmallIntegerField(db_column='MPYear')  # Field name made lowercase.
    mprefno = models.CharField(db_column='MPRefNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mpdate = models.DateTimeField(db_column='MPDate', blank=True, null=True)  # Field name made lowercase.
    refno = models.CharField(db_column='RefNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    mainimagepath = models.CharField(db_column='MainImagePath', max_length=511, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    shipmentcompleted = models.SmallIntegerField(db_column='ShipmentCompleted')  # Field name made lowercase.
    closed = models.SmallIntegerField(db_column='Closed')  # Field name made lowercase.
    yarnporaised = models.IntegerField(db_column='YarnPORaised')  # Field name made lowercase.
    fabricporaised = models.IntegerField(db_column='FabricPORaised')  # Field name made lowercase.
    acceporaised = models.IntegerField(db_column='AccePORaised')  # Field name made lowercase.
    yarndelvraised = models.IntegerField(db_column='YarnDelvRaised')  # Field name made lowercase.
    knittingpgmraised = models.IntegerField(db_column='KnittingPgmRaised')  # Field name made lowercase.
    fabricdelvraised = models.IntegerField(db_column='FabricDelvRaised')  # Field name made lowercase.
    completedwo = models.SmallIntegerField(db_column='CompletedWO')  # Field name made lowercase.
    repeatorders = models.SmallIntegerField(db_column='RepeatOrders', blank=True, null=True)  # Field name made lowercase.
    seasonid = models.IntegerField(db_column='SeasonID', blank=True, null=True)  # Field name made lowercase.
    seasonyear = models.SmallIntegerField(db_column='SeasonYear', blank=True, null=True)  # Field name made lowercase.
    statusid = models.SmallIntegerField(db_column='StatusID')  # Field name made lowercase.
    sorequired = models.SmallIntegerField(db_column='SORequired', blank=True, null=True)  # Field name made lowercase.
    materialplanning = models.SmallIntegerField(db_column='MaterialPlanning', blank=True, null=True)  # Field name made lowercase.
    acceplan_employeeid = models.IntegerField(db_column='AccePlan_EmployeeID', blank=True, null=True)  # Field name made lowercase.
    orderfollowup_employeeid = models.IntegerField(db_column='OrderFollowUp_EmployeeID', blank=True, null=True)  # Field name made lowercase.
    duration = models.DecimalField(db_column='Duration', max_digits=9, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    joborderraised = models.SmallIntegerField(db_column='JobOrderRaised', blank=True, null=True)  # Field name made lowercase.
    horefno = models.CharField(db_column='HORefNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    prodauthorized = models.SmallIntegerField(db_column='ProdAuthorized', blank=True, null=True)  # Field name made lowercase.
    acceincharge_employeeid = models.IntegerField(db_column='AcceIncharge_EmployeeID', blank=True, null=True)  # Field name made lowercase.
    ordercancelled = models.SmallIntegerField(db_column='OrderCancelled', blank=True, null=True)  # Field name made lowercase.
    cancel = models.SmallIntegerField(db_column='Cancel', blank=True, null=True, db_comment='Cancelling the order thru Orde')  # Field name made lowercase.
    yarnstraised = models.IntegerField(db_column='YarnSTRaised', blank=True, null=True)  # Field name made lowercase.
    fabricstraised = models.IntegerField(db_column='FabricSTRaised', blank=True, null=True)  # Field name made lowercase.
    fabriccutraised = models.IntegerField(db_column='FabricCutRaised', blank=True, null=True)  # Field name made lowercase.
    yarnstcraised = models.IntegerField(db_column='YarnSTCRaised', blank=True, null=True)  # Field name made lowercase.
    fabricstcraised = models.IntegerField(db_column='FabricSTCRaised', blank=True, null=True)  # Field name made lowercase.
    fabricincharge_employeeid = models.IntegerField(db_column='FabricIncharge_EmployeeID', blank=True, null=True)  # Field name made lowercase.
    purchaseprice = models.DecimalField(db_column='PurchasePrice', max_digits=19, decimal_places=4)  # Field name made lowercase.
    purchasepricetype = models.SmallIntegerField(db_column='PurchasePriceType')  # Field name made lowercase.
    piecercptraised = models.IntegerField(db_column='PieceRcptRaised', blank=True, null=True)  # Field name made lowercase.
    piecestkraised = models.IntegerField(db_column='PieceStkRaised', blank=True, null=True)  # Field name made lowercase.
    pieceprodraised = models.IntegerField(db_column='PieceProdRaised', blank=True, null=True)  # Field name made lowercase.
    aprvlsubraised = models.IntegerField(db_column='AprvlSubRaised', blank=True, null=True)  # Field name made lowercase.
    ihapprvlraised = models.IntegerField(db_column='IHApprvlRaised', blank=True, null=True)  # Field name made lowercase.
    billexpenseraised = models.IntegerField(db_column='BillExpenseRaised', blank=True, null=True)  # Field name made lowercase.
    docproformainvraised = models.IntegerField(db_column='DocProformaInvRaised', blank=True, null=True)  # Field name made lowercase.
    doclcraised = models.IntegerField(db_column='DocLCRaised', blank=True, null=True)  # Field name made lowercase.
    docinvraised = models.IntegerField(db_column='DocInvRaised', blank=True, null=True)  # Field name made lowercase.
    gendlvyraised = models.IntegerField(db_column='GenDlvyRaised', blank=True, null=True)  # Field name made lowercase.
    geninwdraised = models.IntegerField(db_column='GenInwdRaised', blank=True, null=True)  # Field name made lowercase.
    mktcostingraised = models.IntegerField(db_column='MktCostingRaised', blank=True, null=True)  # Field name made lowercase.
    accplanraised = models.IntegerField(db_column='AccPlanRaised', blank=True, null=True)  # Field name made lowercase.
    prdrateplanraised = models.IntegerField(db_column='PrdRatePlanRaised', blank=True, null=True)  # Field name made lowercase.
    prdctngfabrcptraised = models.IntegerField(db_column='PrdCtngFabRcptRaised', blank=True, null=True)  # Field name made lowercase.
    qcprdcommentsraised = models.IntegerField(db_column='QCPrdCommentsRaised', blank=True, null=True)  # Field name made lowercase.
    qcmesurechartraised = models.IntegerField(db_column='QCMesureChartRaised', blank=True, null=True)  # Field name made lowercase.
    qccmtquotraised = models.IntegerField(db_column='QCCMTQuotRaised', blank=True, null=True)  # Field name made lowercase.
    sampleorderraised = models.IntegerField(db_column='SampleOrderRaised', blank=True, null=True)  # Field name made lowercase.
    sheduleplanraised = models.IntegerField(db_column='ShedulePlanRaised', blank=True, null=True)  # Field name made lowercase.
    prdsheduleraised = models.IntegerField(db_column='PrdSheduleRaised', blank=True, null=True)  # Field name made lowercase.
    despatchstatusraised = models.IntegerField(db_column='DespatchStatusRaised', blank=True, null=True)  # Field name made lowercase.
    workorderraised = models.IntegerField(db_column='WorkOrderRaised', blank=True, null=True)  # Field name made lowercase.
    accstkraised = models.IntegerField(db_column='AccStkRaised', blank=True, null=True)  # Field name made lowercase.
    accstkcompraised = models.IntegerField(db_column='AccStkCompRaised', blank=True, null=True)  # Field name made lowercase.
    styarnreqraised = models.IntegerField(db_column='STYarnReqRaised', blank=True, null=True)  # Field name made lowercase.
    stfabricreqraised = models.IntegerField(db_column='STFabricReqRaised', blank=True, null=True)  # Field name made lowercase.
    accporaised = models.IntegerField(db_column='AccPORaised', blank=True, null=True)  # Field name made lowercase.
    accprocessdlvyraised = models.IntegerField(db_column='AccProcessDlvyRaised', blank=True, null=True)  # Field name made lowercase.
    recalculatepl = models.SmallIntegerField(db_column='ReCalculatePL')  # Field name made lowercase.
    imagedesc = models.CharField(db_column='ImageDesc', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    edate = models.DateTimeField(db_column='EDate', blank=True, null=True)  # Field name made lowercase.
    insdate = models.DateTimeField(blank=True, null=True)
    vessel_dt = models.DateTimeField(db_column='Vessel_DT', blank=True, null=True)  # Field name made lowercase.
    contractno = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    # ordid = models.AutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'txOrderDetStyles'



class Txorddetstylzudfs(models.Model):
    # pk = models.CompositePrimaryKey('No', 'StyleNo', 'ItemNo1')
    companyid = models.IntegerField(db_column='CompanyID')  # Field name made lowercase.
    orderno = models.CharField(db_column='OrderNo',primary_key=True,max_length=150)  # Field name made lowercase.
    year = models.SmallIntegerField(db_column='Year')  # Field name made lowercase.
    no = models.CharField(db_column='No', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    styleno = models.SmallIntegerField(db_column='StyleNo')  # Field name made lowercase.
    itemno1 = models.SmallIntegerField(db_column='ItemNo1')  # Field name made lowercase.
    itemid = models.IntegerField(db_column='ItemID')  # Field name made lowercase.
    value = models.CharField(db_column='Value', max_length=750, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'txOrdDetStylzUDFs'


class Mbuyers(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True,)  # Field name made lowercase.
    name = models.CharField(db_column='Name', unique=True, max_length=40, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    alias = models.CharField(db_column='Alias', unique=True, max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    address1 = models.CharField(db_column='Address1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address2 = models.CharField(db_column='Address2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address3 = models.CharField(db_column='Address3', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    city = models.CharField(db_column='City', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    pin = models.CharField(db_column='Pin', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryid = models.IntegerField(db_column='CountryID', blank=True, null=True)  # Field name made lowercase.
    phone1 = models.CharField(db_column='Phone1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    phone2 = models.CharField(db_column='Phone2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tngst = models.CharField(db_column='TNGST', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cst = models.CharField(db_column='CST', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fax = models.CharField(db_column='Fax', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='WebSite', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    link = models.SmallIntegerField(db_column='Link', blank=True, null=True)  # Field name made lowercase.
    agentid = models.IntegerField(db_column='AgentID', blank=True, null=True)  # Field name made lowercase.
    isactive = models.BooleanField(db_column='IsActive')  # Field name made lowercase.
    ledgerid = models.IntegerField(db_column='LedgerID', blank=True, null=True)  # Field name made lowercase.
    currencyid = models.IntegerField(db_column='CurrencyID')  # Field name made lowercase.
    exp_qty = models.DecimalField(db_column='Exp_Qty', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    amount = models.DecimalField(db_column='Amount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    isseasonal = models.BooleanField(db_column='isSeasonal', blank=True, null=True)  # Field name made lowercase.
    otherinfo = models.CharField(db_column='OtherInfo', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    statutoryinfo = models.CharField(db_column='StatutoryInfo', max_length=4000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'mBuyers'



class Msuppliers(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    name = models.CharField(db_column='Name', unique=True, max_length=35, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    alias = models.CharField(db_column='Alias', unique=True, max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    code = models.CharField(db_column='Code', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address1 = models.CharField(db_column='Address1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address2 = models.CharField(db_column='Address2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    address3 = models.CharField(db_column='Address3', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cityid = models.IntegerField(db_column='CityID', blank=True, null=True)  # Field name made lowercase.
    pin = models.CharField(db_column='Pin', max_length=15, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    countryid = models.IntegerField(db_column='CountryID', blank=True, null=True)  # Field name made lowercase.
    phone1 = models.CharField(db_column='Phone1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    phone2 = models.CharField(db_column='Phone2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    fax = models.CharField(db_column='Fax', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    email = models.CharField(db_column='Email', max_length=200, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    contactperson = models.CharField(db_column='ContactPerson', max_length=35, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tngst = models.CharField(db_column='TNGST', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cst = models.CharField(db_column='CST', max_length=20, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    website = models.CharField(db_column='Website', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    suppliergroupid = models.IntegerField(db_column='SupplierGroupID', blank=True, null=True)  # Field name made lowercase.
    ledgerid = models.IntegerField(db_column='LedgerID', blank=True, null=True)  # Field name made lowercase.
    pfcode = models.CharField(db_column='PFCode', max_length=25, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    esicode = models.CharField(db_column='ESICode', max_length=25, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    isactive = models.SmallIntegerField(db_column='IsActive', blank=True, null=True)  # Field name made lowercase.
    inactiveremarks = models.CharField(db_column='InActiveRemarks', max_length=1000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    itemdesc = models.CharField(db_column='ItemDesc', max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    stateid = models.IntegerField(db_column='StateID', blank=True, null=True)  # Field name made lowercase.
    unregistered = models.SmallIntegerField(db_column='Unregistered', blank=True, null=True)  # Field name made lowercase.
    creditdays = models.IntegerField(db_column='CreditDays', blank=True, null=True)  # Field name made lowercase.
    gstno = models.CharField(db_column='GSTNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'mSuppliers'

class OCompany(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    company_name = models.CharField(db_column='Company_Name', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'dbo.O_company'


class AccPlanPoPiPlusMinus(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50,primary_key=True)  # Field name made lowercase.
    accessorygroup = models.CharField(db_column='AccessoryGroup', max_length=35, blank=True, null=True)  # Field name made lowercase.
    accessory = models.CharField(db_column='Accessory', max_length=35, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    accessorysize = models.CharField(db_column='AccessorySize', max_length=50, blank=True, null=True)  # Field name made lowercase.
    plan = models.DecimalField(db_column='Plan', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    po = models.DecimalField(db_column='PO', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    inward = models.DecimalField(db_column='InWard', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    plus = models.DecimalField(db_column='Plus', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    minus = models.DecimalField(db_column='Minus', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Acc_Plan_Po_Pi_Plus_Minus'

class AccImage(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50,primary_key=True)  # Field name made lowercase.
    grp = models.CharField(db_column='Grp', max_length=50, blank=True, null=True)  # Field name made lowercase.
    descr = models.CharField(db_column='Descr', max_length=50, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    siz = models.CharField(db_column='SIZ', max_length=50, blank=True, null=True)  # Field name made lowercase.
    acctype = models.CharField(db_column='Acctype', max_length=15, blank=True, null=True)  # Field name made lowercase.
    image = models.CharField(db_column='Image', max_length=8000, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Acc_Image'


class AccPoVsPi(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50, primary_key=True)  # Field name made lowercase.
    supplier = models.CharField(db_column='Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    date = models.DateTimeField(db_column='Date')  # Field name made lowercase.
    pidate = models.DateTimeField(db_column='PiDate', blank=True, null=True)  # Field name made lowercase.
    accessorygroup = models.CharField(db_column='AccessoryGroup', max_length=35, blank=True, null=True)  # Field name made lowercase.
    accessory = models.CharField(db_column='Accessory', max_length=35, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50)  # Field name made lowercase.
    days = models.IntegerField(db_column='Days', blank=True, null=True)  # Field name made lowercase.
    completed = models.SmallIntegerField(db_column='Completed')  # Field name made lowercase.
    accessorysize = models.CharField(db_column='AccessorySize', max_length=50)  # Field name made lowercase.
    po = models.DecimalField(db_column='PO', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    pi = models.DecimalField(db_column='PI', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Acc_Po_vs_Pi'

class AccessoryInwardPending(models.Model):
    no = models.IntegerField(db_column='No', primary_key=True)  # Field name made lowercase.
    duedate = models.DateTimeField(db_column='DueDate', blank=True, null=True)  # Field name made lowercase.
    date = models.DateTimeField(db_column='Date')  # Field name made lowercase.
    supplierid = models.IntegerField(db_column='SupplierID')  # Field name made lowercase.
    supplier = models.CharField(db_column='Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    accessorygroupid = models.IntegerField(db_column='AccessoryGroupID')  # Field name made lowercase.
    accessorygroup = models.CharField(db_column='AccessoryGroup', max_length=35, blank=True, null=True)  # Field name made lowercase.
    accessoryid = models.IntegerField(db_column='AccessoryID')  # Field name made lowercase.
    accessory = models.CharField(db_column='Accessory', max_length=35, blank=True, null=True)  # Field name made lowercase.
    completed = models.SmallIntegerField(db_column='Completed')  # Field name made lowercase.
    against = models.SmallIntegerField(db_column='Against')  # Field name made lowercase.
    dueindays = models.IntegerField(db_column='DueinDays', blank=True, null=True)  # Field name made lowercase.
    orderno = models.CharField(db_column='OrderNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    sizeid = models.IntegerField(db_column='SizeID', blank=True, null=True)  # Field name made lowercase.
    sizename = models.CharField(db_column='SizeName', max_length=50, blank=True, null=True)  # Field name made lowercase.
    colourid = models.IntegerField(db_column='ColourID', blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    poquantity = models.DecimalField(db_column='PoQuantity', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    balance = models.DecimalField(db_column='Balance', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    piquanity = models.DecimalField(db_column='PiQuanity', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Accessory_Inward_Pending'

class Omsbalancediff(models.Model):
    ledgername = models.CharField(db_column='LedgerName', max_length=100, primary_key=True)  # Field name made lowercase.
    talled = models.CharField(db_column='TALLED', max_length=500, blank=True, null=True)  # Field name made lowercase.
    tallyledgername = models.CharField(max_length=500, blank=True, null=True)
    tallyclosingbalance = models.IntegerField(db_column='TallyClosingBalance', blank=True, null=True)  # Field name made lowercase.
    omsbal = models.IntegerField(db_column='OMSBal')  # Field name made lowercase.
    diff = models.IntegerField(db_column='Diff', blank=True, null=True)  # Field name made lowercase.
    primarygroup = models.CharField(db_column='PrimaryGroup', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'omsbalancediff'
        
class KnittingStatus(models.Model):
    hex = models.CharField(max_length=15, blank=True, null=True)
    img_fpath = models.CharField(db_column='Img_Fpath', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=50, blank=True, null=True)
    ft = models.CharField(max_length=9)
    orderno = models.CharField(max_length=50, primary_key=True)
    fabricid = models.IntegerField()
    colourid = models.IntegerField(db_column='ColourID', blank=True, null=True)  # Field name made lowercase.
    diaid = models.IntegerField()
    reqd = models.DecimalField(db_column='Reqd', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    prog = models.DecimalField(db_column='Prog', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    bal = models.DecimalField(max_digits=38, decimal_places=4, blank=True, null=True)
    mp_pen = models.CharField(db_column='MP_Pen', max_length=38, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'knitting_Status'

class FabKnitProgramPendingK(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50,primary_key=True)  # Field name made lowercase.
    mainimagepath = models.CharField(db_column='MainImagePath', max_length=511, blank=True, null=True)  # Field name made lowercase.
    planweight = models.DecimalField(db_column='PlanWeight', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    progstatus = models.CharField(db_column='ProgStatus', max_length=7)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fab_Knit_Program_Pending_K'
        
class YarnPurchaseStatus(models.Model):
    m1 = models.IntegerField()
    m2 = models.IntegerField()
    fab = models.IntegerField()
    cut = models.IntegerField()
    f = models.IntegerField()
    red = models.IntegerField(db_column='RED')  # Field name made lowercase.
    green = models.IntegerField(db_column='GREEN')  # Field name made lowercase.
    blue = models.IntegerField(db_column='BLUE')  # Field name made lowercase.
    status = models.CharField(db_column='Status', max_length=150)  # Field name made lowercase.
    status_flag = models.CharField(db_column='Status_Flag', max_length=500)  # Field name made lowercase.
    jobno_yarn_purchase_status = models.CharField(db_column='Jobno Yarn Purchase Status', max_length=50,primary_key=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    pros = models.CharField(db_column='Pros', max_length=13)  # Field name made lowercase.
    counts = models.CharField(db_column='Counts', max_length=35)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50)  # Field name made lowercase.
    b_mill = models.CharField(db_column='B_Mill', max_length=35)  # Field name made lowercase.
    b_supplier = models.CharField(db_column='B_Supplier', max_length=35)  # Field name made lowercase.
    pono = models.IntegerField(db_column='PONO')  # Field name made lowercase.
    b_rate = models.DecimalField(db_column='B_Rate', max_digits=19, decimal_places=4)  # Field name made lowercase.
    reqd = models.DecimalField(db_column='Reqd', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    pokgs = models.DecimalField(max_digits=38, decimal_places=4)
    reckgs = models.DecimalField(db_column='Reckgs', max_digits=38, decimal_places=4)  # Field name made lowercase.
    trs = models.DecimalField(max_digits=38, decimal_places=4)
    bpokgs = models.DecimalField(db_column='BPOKGs', max_digits=38, decimal_places=4)  # Field name made lowercase.
    breckgs = models.DecimalField(db_column='BReckgs', max_digits=38, decimal_places=4)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Yarn_Purchase_Status'


class YarnProcess(models.Model):
    lz_no = models.IntegerField(db_column='LZ_No')  # Field name made lowercase.
    le_date = models.DateTimeField(db_column='LE_Date')  # Field name made lowercase.
    supplierdcdate = models.DateTimeField(db_column='SupplierDCDate')  # Field name made lowercase.
    lz_reference = models.CharField(db_column='LZ_Reference', max_length=50, blank=True, null=True)  # Field name made lowercase.
    lz_processer = models.CharField(db_column='LZ_Processer', max_length=35, blank=True, null=True)  # Field name made lowercase.
    lz_supplier_dcno = models.CharField(db_column='LZ_Supplier DcNo', max_length=20)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_ourdcno = models.IntegerField(db_column='LZ_OurDcNo',primary_key=True)  # Field name made lowercase.
    lz_process = models.CharField(db_column='LZ_Process', max_length=35, blank=True, null=True)  # Field name made lowercase.
    lz_against = models.CharField(db_column='LZ_Against', max_length=55, blank=True, null=True)  # Field name made lowercase.
    lz_incharge = models.CharField(db_column='LZ_Incharge', max_length=35, blank=True, null=True)  # Field name made lowercase.
    rf_weight = models.DecimalField(db_column='RF_Weight', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    totaldcweight = models.DecimalField(db_column='TotalDCWeight', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    totalaccpweight = models.DecimalField(db_column='TotalAccpWeight', max_digits=18, decimal_places=4)  # Field name made lowercase.
    lz_bill_recd = models.CharField(db_column='LZ_Bill Recd', max_length=3)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_audited = models.CharField(db_column='LZ_Audited', max_length=3)  # Field name made lowercase.
    lz_billpassed = models.CharField(db_column='LZ_BillPassed', max_length=3)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Yarn_process'
        
class VueYarnStock(models.Model):
    date = models.DateTimeField()
    supplierid = models.IntegerField()
    suppliername = models.CharField(max_length=35, blank=True, null=True)
    orderno = models.CharField(max_length=50, primary_key=True)
    yarnid = models.IntegerField(blank=True, null=True)
    yarnname = models.CharField(max_length=35)
    colourid = models.IntegerField(blank=True, null=True)
    clrname = models.CharField(max_length=50)
    kg = models.DecimalField(max_digits=38, decimal_places=10, blank=True, null=True)
    rate = models.DecimalField(max_digits=38, decimal_places=19)

    class Meta:
        managed = False
        db_table = 'vue_Yarn_Stock'

class FabKnitYarnSummary(models.Model):
    orderno = models.CharField(db_column='OrderNo', max_length=50,primary_key=True)  # Field name made lowercase.
    hex = models.CharField(max_length=15, blank=True, null=True)
    img_fpath = models.CharField(db_column='Img_Fpath', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    no = models.IntegerField(db_column='No')  # Field name made lowercase.
    yarntype = models.CharField(db_column='YarnType', max_length=35, blank=True, null=True)  # Field name made lowercase.
    yarn = models.CharField(max_length=35, blank=True, null=True)
    colour = models.CharField(db_column='Colour', max_length=50)  # Field name made lowercase.
    deliver = models.DecimalField(db_column='Deliver', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    consume = models.DecimalField(db_column='Consume', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    return_field = models.DecimalField(db_column='Return', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed because it was a Python reserved word.
    balance = models.DecimalField(max_digits=38, decimal_places=4, blank=True, null=True)
    balance_field = models.DecimalField(db_column='[Balance%]', max_digits=5, decimal_places=2)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'Fab_Knit_Yarn_Summary'

class Paymentdt(models.Model):
    no = models.IntegerField(db_column='No')  # Field name made lowercase.
    edate = models.DateTimeField(db_column='EDate', blank=True, null=True)  # Field name made lowercase.
    billdate = models.DateTimeField(db_column='BillDate')  # Field name made lowercase.
    billno = models.CharField(db_column='BillNo', max_length=63, primary_key=True)  # Field name made lowercase.
    billno1 = models.CharField(max_length=50)
    paymentdate = models.DateTimeField(blank=True, null=True)
    daysbetweenbillandpayment = models.IntegerField(db_column='DaysBetweenBillAndPayment', blank=True, null=True)  # Field name made lowercase.
    module1 = models.CharField(db_column='Module1', max_length=50, blank=True, null=True)  # Field name made lowercase.
    daysbetweenbillandedate = models.IntegerField(db_column='DaysBetweenBillAndEDate', blank=True, null=True)  # Field name made lowercase.
    module = models.CharField(db_column='Module', max_length=255, blank=True, null=True)  # Field name made lowercase.
    suppliers = models.CharField(db_column='Suppliers', max_length=35, blank=True, null=True)  # Field name made lowercase.
    employees = models.CharField(db_column='Employees', max_length=35, blank=True, null=True)  # Field name made lowercase.
    amount = models.DecimalField(db_column='Amount', max_digits=19, decimal_places=4)  # Field name made lowercase.
    billpassed = models.SmallIntegerField(db_column='BillPassed')  # Field name made lowercase.
    br_ageing = models.IntegerField(db_column='BR Ageing', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    billdate_ageing = models.IntegerField(db_column='BillDate Ageing', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.

    class Meta:
        managed = False
        db_table = 'paymentdt'





class VueQc(models.Model):
    rownum = models.BigIntegerField(db_column='RowNum', primary_key=True)  # Field name made lowercase.
    id = models.IntegerField()
    name = models.CharField(max_length=35, blank=True, null=True)
    t = models.CharField(max_length=3)

    class Meta:
        managed = False
        db_table = 'vue_qc'




class VueAdGrid1(models.Model):
    rn = models.BigIntegerField(primary_key=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    dept = models.CharField(max_length=50, blank=True, null=True)
    category = models.CharField(db_column='Category', max_length=50, blank=True, null=True)
    sl = models.IntegerField()
    dt = models.DateTimeField()
    id = models.IntegerField()
    mins = models.DecimalField(max_digits=18, decimal_places=2)
    sv = models.DecimalField(max_digits=18, decimal_places=2)
    m = models.IntegerField(blank=True, null=True)
    pers = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    photo = models.CharField(max_length=400, blank=True, null=True)
    amt = models.DecimalField(max_digits=37, decimal_places=4, blank=True, null=True) 
    salary = models.DecimalField(db_column='Salary', max_digits=18, decimal_places=2, blank=True, null=True)
    

    class Meta:
        managed = False
        db_table = 'vue_ad_grid1'


class VueAdGrid2(models.Model):
    rn = models.BigIntegerField(primary_key=True)
    dt = models.DateTimeField(blank=True, null=True)
    empid = models.IntegerField(blank=True, null=True)
    jobno = models.CharField(max_length=50, blank=True, null=True)
    mainimagepath = models.CharField(max_length=511, blank=True, null=True)
    topbottom_des = models.CharField(db_column='TopBottom_des', max_length=50, blank=True, null=True)  # Field name made lowercase.
    process_des = models.CharField(db_column='Process_des', max_length=150, blank=True, null=True)  # Field name made lowercase.
    m = models.IntegerField(blank=True, null=True)
    prodqty = models.IntegerField(blank=True, null=True)
    mistake_des = models.CharField(db_column='Mistake_des', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'vue_ad_grid2'






# class Txorderdetstyles(models.Model):
#     companyid = models.IntegerField(db_column='CompanyID', blank=True, null=True)  # Field name made lowercase.
#     orderno = models.CharField(db_column='OrderNo', primary_key=True,)  # Field name made lowercase.
#     no = models.CharField(db_column='No', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
#     year = models.SmallIntegerField(db_column='Year')  # Field name made lowercase.
#     itemno = models.SmallIntegerField(db_column='ItemNo')  # Field name made lowercase.
#     date = models.DateTimeField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
#     ordertype = models.SmallIntegerField(db_column='OrderType', blank=True, null=True)  # Field name made lowercase.
#     customerid = models.IntegerField(db_column='CustomerID', blank=True, null=True)  # Field name made lowercase.
#     departmentid = models.IntegerField(db_column='DepartmentID', blank=True, null=True)  # Field name made lowercase.
#     reference = models.CharField(db_column='Reference', max_length=2100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     pono = models.CharField(db_column='PONo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     podate = models.DateTimeField(db_column='PODate', blank=True, null=True)  # Field name made lowercase.
#     finaldelvdate = models.DateTimeField(db_column='FinalDelvDate', blank=True, null=True)  # Field name made lowercase.
#     ourdelvdate = models.DateTimeField(db_column='OurDelvDate', blank=True, null=True)  # Field name made lowercase.
#     quantity = models.DecimalField(db_column='Quantity', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
#     quantityactual = models.DecimalField(db_column='QuantityActual', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
#     quantityextra = models.DecimalField(db_column='QuantityExtra', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
#     uom = models.SmallIntegerField(db_column='UOM', blank=True, null=True)  # Field name made lowercase.
#     pcsperpack = models.DecimalField(db_column='PcsPerPack', max_digits=18, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
#     orderconfyear = models.SmallIntegerField(db_column='OrderConfYear')  # Field name made lowercase.
#     orderconfno = models.SmallIntegerField(db_column='OrderConfNo')  # Field name made lowercase.
#     styleid = models.IntegerField(db_column='StyleID')  # Field name made lowercase.
#     stylename = models.CharField(db_column='StyleName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
#     styledesc = models.CharField(db_column='StyleDesc', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     categoryid = models.IntegerField(db_column='CategoryID', blank=True, null=True)  # Field name made lowercase.
#     packingtype = models.SmallIntegerField(db_column='PackingType')  # Field name made lowercase.
#     finalinspby = models.SmallIntegerField(db_column='FinalInspBy')  # Field name made lowercase.
#     testagencyid = models.IntegerField(db_column='TestAgencyID')  # Field name made lowercase.
#     measurementscale = models.SmallIntegerField(db_column='MeasurementScale')  # Field name made lowercase.
#     measurementscalemp = models.SmallIntegerField(db_column='MeasurementScaleMP')  # Field name made lowercase.
#     completedmc = models.SmallIntegerField(db_column='CompletedMC')  # Field name made lowercase.
#     completedapl = models.SmallIntegerField(db_column='CompletedAPL')  # Field name made lowercase.
#     completedacl = models.SmallIntegerField(db_column='CompletedACL')  # Field name made lowercase.
#     completedlt = models.SmallIntegerField(db_column='CompletedLT')  # Field name made lowercase.
#     completeddes = models.SmallIntegerField(db_column='CompletedDES')  # Field name made lowercase.
#     completeddoc = models.SmallIntegerField(db_column='CompletedDOC')  # Field name made lowercase.
#     completedsp = models.SmallIntegerField(db_column='CompletedSP')  # Field name made lowercase.
#     quality = models.CharField(db_column='Quality', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     stitching = models.CharField(db_column='Stitching', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     packing = models.CharField(db_column='Packing', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     comments = models.CharField(db_column='Comments', max_length=2000, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     isprinted = models.SmallIntegerField(db_column='IsPrinted')  # Field name made lowercase.
#     isembroided = models.SmallIntegerField(db_column='IsEmbroided')  # Field name made lowercase.
#     isothers = models.SmallIntegerField(db_column='IsOthers')  # Field name made lowercase.
#     printinstr = models.CharField(db_column='PrintInstr', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     embroidryinstr = models.CharField(db_column='EmbroidryInstr', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     othersinstr = models.CharField(db_column='OthersInstr', max_length=255, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     workbookno = models.CharField(db_column='WorkBookNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     workbookno_a = models.CharField(db_column='WorkBookNo_A', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     extra = models.DecimalField(db_column='Extra', max_digits=5, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
#     authorized = models.SmallIntegerField(db_column='Authorized')  # Field name made lowercase.
#     mpauthorized = models.SmallIntegerField(db_column='MPAuthorized')  # Field name made lowercase.
#     acceauthorized = models.SmallIntegerField(db_column='AcceAuthorized')  # Field name made lowercase.
#     supplierid = models.IntegerField(db_column='SupplierID')  # Field name made lowercase.
#     yarnsupplied = models.SmallIntegerField(db_column='YarnSupplied')  # Field name made lowercase.
#     fabricsupplied = models.SmallIntegerField(db_column='FabricSupplied')  # Field name made lowercase.
#     productiontype = models.SmallIntegerField(db_column='ProductionType')  # Field name made lowercase.
#     productionid = models.IntegerField(db_column='ProductionID')  # Field name made lowercase.
#     merchandiserid = models.IntegerField(db_column='MerchandiserID')  # Field name made lowercase.
#     qltycontrollerid = models.IntegerField(db_column='QltyControllerID')  # Field name made lowercase.
#     mpyear = models.SmallIntegerField(db_column='MPYear')  # Field name made lowercase.
#     mprefno = models.CharField(db_column='MPRefNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     mpdate = models.DateTimeField(db_column='MPDate', blank=True, null=True)  # Field name made lowercase.
#     refno = models.CharField(db_column='RefNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     mainimagepath = models.CharField(db_column='MainImagePath', max_length=511, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     shipmentcompleted = models.SmallIntegerField(db_column='ShipmentCompleted')  # Field name made lowercase.
#     closed = models.SmallIntegerField(db_column='Closed')  # Field name made lowercase.
#     yarnporaised = models.IntegerField(db_column='YarnPORaised')  # Field name made lowercase.
#     fabricporaised = models.IntegerField(db_column='FabricPORaised')  # Field name made lowercase.
#     acceporaised = models.IntegerField(db_column='AccePORaised')  # Field name made lowercase.
#     yarndelvraised = models.IntegerField(db_column='YarnDelvRaised')  # Field name made lowercase.
#     knittingpgmraised = models.IntegerField(db_column='KnittingPgmRaised')  # Field name made lowercase.
#     fabricdelvraised = models.IntegerField(db_column='FabricDelvRaised')  # Field name made lowercase.
#     completedwo = models.SmallIntegerField(db_column='CompletedWO')  # Field name made lowercase.
#     repeatorders = models.SmallIntegerField(db_column='RepeatOrders', blank=True, null=True)  # Field name made lowercase.
#     seasonid = models.IntegerField(db_column='SeasonID', blank=True, null=True)  # Field name made lowercase.
#     seasonyear = models.SmallIntegerField(db_column='SeasonYear', blank=True, null=True)  # Field name made lowercase.
#     statusid = models.SmallIntegerField(db_column='StatusID')  # Field name made lowercase.
#     sorequired = models.SmallIntegerField(db_column='SORequired', blank=True, null=True)  # Field name made lowercase.
#     materialplanning = models.SmallIntegerField(db_column='MaterialPlanning', blank=True, null=True)  # Field name made lowercase.
#     acceplan_employeeid = models.IntegerField(db_column='AccePlan_EmployeeID', blank=True, null=True)  # Field name made lowercase.
#     orderfollowup_employeeid = models.IntegerField(db_column='OrderFollowUp_EmployeeID', blank=True, null=True)  # Field name made lowercase.
#     duration = models.DecimalField(db_column='Duration', max_digits=9, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
#     joborderraised = models.SmallIntegerField(db_column='JobOrderRaised', blank=True, null=True)  # Field name made lowercase.
#     horefno = models.CharField(db_column='HORefNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     prodauthorized = models.SmallIntegerField(db_column='ProdAuthorized', blank=True, null=True)  # Field name made lowercase.
#     acceincharge_employeeid = models.IntegerField(db_column='AcceIncharge_EmployeeID', blank=True, null=True)  # Field name made lowercase.
#     ordercancelled = models.SmallIntegerField(db_column='OrderCancelled', blank=True, null=True)  # Field name made lowercase.
#     cancel = models.SmallIntegerField(db_column='Cancel', blank=True, null=True, db_comment='Cancelling the order thru Orde')  # Field name made lowercase.
#     yarnstraised = models.IntegerField(db_column='YarnSTRaised', blank=True, null=True)  # Field name made lowercase.
#     fabricstraised = models.IntegerField(db_column='FabricSTRaised', blank=True, null=True)  # Field name made lowercase.
#     fabriccutraised = models.IntegerField(db_column='FabricCutRaised', blank=True, null=True)  # Field name made lowercase.
#     yarnstcraised = models.IntegerField(db_column='YarnSTCRaised', blank=True, null=True)  # Field name made lowercase.
#     fabricstcraised = models.IntegerField(db_column='FabricSTCRaised', blank=True, null=True)  # Field name made lowercase.
#     fabricincharge_employeeid = models.IntegerField(db_column='FabricIncharge_EmployeeID', blank=True, null=True)  # Field name made lowercase.
#     purchaseprice = models.DecimalField(db_column='PurchasePrice', max_digits=19, decimal_places=4)  # Field name made lowercase.
#     purchasepricetype = models.SmallIntegerField(db_column='PurchasePriceType')  # Field name made lowercase.
#     piecercptraised = models.IntegerField(db_column='PieceRcptRaised', blank=True, null=True)  # Field name made lowercase.
#     piecestkraised = models.IntegerField(db_column='PieceStkRaised', blank=True, null=True)  # Field name made lowercase.
#     pieceprodraised = models.IntegerField(db_column='PieceProdRaised', blank=True, null=True)  # Field name made lowercase.
#     aprvlsubraised = models.IntegerField(db_column='AprvlSubRaised', blank=True, null=True)  # Field name made lowercase.
#     ihapprvlraised = models.IntegerField(db_column='IHApprvlRaised', blank=True, null=True)  # Field name made lowercase.
#     billexpenseraised = models.IntegerField(db_column='BillExpenseRaised', blank=True, null=True)  # Field name made lowercase.
#     docproformainvraised = models.IntegerField(db_column='DocProformaInvRaised', blank=True, null=True)  # Field name made lowercase.
#     doclcraised = models.IntegerField(db_column='DocLCRaised', blank=True, null=True)  # Field name made lowercase.
#     docinvraised = models.IntegerField(db_column='DocInvRaised', blank=True, null=True)  # Field name made lowercase.
#     gendlvyraised = models.IntegerField(db_column='GenDlvyRaised', blank=True, null=True)  # Field name made lowercase.
#     geninwdraised = models.IntegerField(db_column='GenInwdRaised', blank=True, null=True)  # Field name made lowercase.
#     mktcostingraised = models.IntegerField(db_column='MktCostingRaised', blank=True, null=True)  # Field name made lowercase.
#     accplanraised = models.IntegerField(db_column='AccPlanRaised', blank=True, null=True)  # Field name made lowercase.
#     prdrateplanraised = models.IntegerField(db_column='PrdRatePlanRaised', blank=True, null=True)  # Field name made lowercase.
#     prdctngfabrcptraised = models.IntegerField(db_column='PrdCtngFabRcptRaised', blank=True, null=True)  # Field name made lowercase.
#     qcprdcommentsraised = models.IntegerField(db_column='QCPrdCommentsRaised', blank=True, null=True)  # Field name made lowercase.
#     qcmesurechartraised = models.IntegerField(db_column='QCMesureChartRaised', blank=True, null=True)  # Field name made lowercase.
#     qccmtquotraised = models.IntegerField(db_column='QCCMTQuotRaised', blank=True, null=True)  # Field name made lowercase.
#     sampleorderraised = models.IntegerField(db_column='SampleOrderRaised', blank=True, null=True)  # Field name made lowercase.
#     sheduleplanraised = models.IntegerField(db_column='ShedulePlanRaised', blank=True, null=True)  # Field name made lowercase.
#     prdsheduleraised = models.IntegerField(db_column='PrdSheduleRaised', blank=True, null=True)  # Field name made lowercase.
#     despatchstatusraised = models.IntegerField(db_column='DespatchStatusRaised', blank=True, null=True)  # Field name made lowercase.
#     workorderraised = models.IntegerField(db_column='WorkOrderRaised', blank=True, null=True)  # Field name made lowercase.
#     accstkraised = models.IntegerField(db_column='AccStkRaised', blank=True, null=True)  # Field name made lowercase.
#     accstkcompraised = models.IntegerField(db_column='AccStkCompRaised', blank=True, null=True)  # Field name made lowercase.
#     styarnreqraised = models.IntegerField(db_column='STYarnReqRaised', blank=True, null=True)  # Field name made lowercase.
#     stfabricreqraised = models.IntegerField(db_column='STFabricReqRaised', blank=True, null=True)  # Field name made lowercase.
#     accporaised = models.IntegerField(db_column='AccPORaised', blank=True, null=True)  # Field name made lowercase.
#     accprocessdlvyraised = models.IntegerField(db_column='AccProcessDlvyRaised', blank=True, null=True)  # Field name made lowercase.
#     recalculatepl = models.SmallIntegerField(db_column='ReCalculatePL')  # Field name made lowercase.
#     imagedesc = models.CharField(db_column='ImageDesc', max_length=300, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
#     edate = models.DateTimeField(db_column='EDate', blank=True, null=True)  # Field name made lowercase.
#     insdate = models.DateTimeField(blank=True, null=True)
#     vessel_dt = models.DateTimeField(db_column='Vessel_DT', blank=True, null=True)  # Field name made lowercase.
#     contractno = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
#     # ordid = models.AutoField()

#     class Meta:
#         managed = False
#         db_table = 'txOrderDetStyles'



class Gateinward(models.Model):
    inwardno = models.AutoField(db_column='InwardNo', primary_key=True)  # Field name made lowercase.
    date = models.DateTimeField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    dcno = models.CharField(db_column='DcNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    inwardtype = models.CharField(db_column='Inwardtype', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    party = models.CharField(db_column='Party', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    quantity = models.CharField(db_column='Quantity', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    uom = models.CharField(db_column='UOM', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    verified = models.CharField(db_column='Verified', max_length=250, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    dates = models.DateField(db_column='Dates', blank=True, null=True)  # Field name made lowercase.
    altuom = models.CharField(db_column='Altuom', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    altqty = models.IntegerField(db_column='AltQty', blank=True, null=True)  # Field name made lowercase.
    dateint = models.BigIntegerField(db_column='DateInt', blank=True, null=True)  # Field name made lowercase.
    vehno = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    approve = models.CharField(db_column='Approve', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    # dateint1 = models.BigIntegerField(db_column='DateInt1', blank=True, null=True)  # Field name made lowercase.


    class Meta:
        managed = False
        db_table = 'Gateinward'



class InwardCompare(models.Model):
    g_date = models.DateTimeField(db_column='G_Date', blank=True, null=True)  # Field name made lowercase.
    dateint = models.BigIntegerField(blank=True, null=True)
    datef = models.CharField(db_column='DateF', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    dates = models.DateField(db_column='Dates', blank=True, null=True)  # Field name made lowercase.
    dateint1 = models.BigIntegerField(blank=True, null=True)
    dcno = models.CharField(db_column='DcNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    inwardno = models.IntegerField(db_column='InwardNo',primary_key=True)  # Field name made lowercase.
    inwardtypes = models.CharField(db_column='Inwardtypes', max_length=50, blank=True, null=True)  # Field name made lowercase.
    party1 = models.CharField(db_column='Party1', max_length=50)  # Field name made lowercase.
    quantity = models.CharField(db_column='Quantity', max_length=50, blank=True, null=True)  # Field name made lowercase.
    uom = models.CharField(db_column='UOM', max_length=50, blank=True, null=True)  # Field name made lowercase.
    verified = models.CharField(db_column='Verified', max_length=150, blank=True, null=True)  # Field name made lowercase.
    approve = models.CharField(db_column='Approve', max_length=50, blank=True, null=True)  # Field name made lowercase.
    ver = models.CharField(db_column='Ver', max_length=12)  # Field name made lowercase.
    date = models.DateTimeField(blank=True, null=True)
    bno = models.IntegerField(blank=True, null=True)
    supplierdcno = models.CharField(db_column='SupplierDCNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    supplierdcdate = models.DateTimeField(db_column='SupplierDCDate', blank=True, null=True)  # Field name made lowercase.
    suppdcqty = models.DecimalField(db_column='SuppDcQty', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    party = models.CharField(db_column='Party', max_length=50, blank=True, null=True)  # Field name made lowercase.
    inwqty = models.DecimalField(db_column='InwQty', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    inwardtype = models.CharField(db_column='InwardType', max_length=100, blank=True, null=True)  # Field name made lowercase.
    company = models.CharField(db_column='Company', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Inward_Compare'




class Vpartymast(models.Model):
    party = models.CharField(max_length=35,  primary_key=True)
    inwardtype = models.CharField(db_column='InwardType', max_length=100, blank=True, null=True)  # Field name made lowercase.
    inwuom = models.CharField(db_column='Inwuom', max_length=3)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'vpartymast'


class MVehicle(models.Model):
    vehid = models.AutoField(db_column='VehID',primary_key=True)  # Field name made lowercase.
    vehno = models.CharField(db_column='VehNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(db_column='Type', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    openkm = models.IntegerField(db_column='OpenKm', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'M_Vehicle'


class Vehno(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    vehno = models.CharField(db_column='VehNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Vehno'


class Inward(models.Model):
    date = models.DateTimeField(blank=True, null=True)
    bno = models.IntegerField(primary_key=True)
    supplierdcno = models.CharField(db_column='SupplierDCNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    supplierdcdate = models.DateTimeField(db_column='SupplierDCDate', blank=True, null=True)  # Field name made lowercase.
    suppdcqty = models.DecimalField(db_column='SuppDcQty', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    party = models.CharField(db_column='Party', max_length=50, blank=True, null=True)  # Field name made lowercase.
    inwqty = models.DecimalField(db_column='InwQty', max_digits=38, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    inwardtype = models.CharField(db_column='InwardType', max_length=100, blank=True, null=True)  # Field name made lowercase.
    company = models.CharField(db_column='Company', max_length=50, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Inward'




class Corarlck(models.Model):
    dt = models.DateField()
    rollno = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')
    m1 = models.IntegerField(blank=True, null=True)
    m2 = models.IntegerField(blank=True, null=True)
    m3 = models.IntegerField(blank=True, null=True)
    m4 = models.IntegerField(blank=True, null=True)
    m5 = models.IntegerField(blank=True, null=True)
    remark = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    m6 = models.IntegerField(blank=True, null=True)
    m7 = models.IntegerField(blank=True, null=True)
    m8 = models.IntegerField(blank=True, null=True)
    m9 = models.IntegerField(blank=True, null=True)
    m10 = models.IntegerField(blank=True, null=True)
    empid = models.IntegerField(blank=True, null=True)
    sl = models.AutoField(primary_key=True)
    mins = models.IntegerField(blank=True, null=True)
    dia = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    m11 = models.IntegerField(blank=True, null=True)
    m12 = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'CoraRlck'


class CoraRollcheck(models.Model):
    trn = models.CharField(db_column='Trn', max_length=1)  # Field name made lowercase.
    jobno = models.CharField(db_column='JobNo', max_length=50,primary_key=True)  # Field name made lowercase.
    company = models.CharField(db_column='Company', max_length=11)  # Field name made lowercase.
    year = models.IntegerField(db_column='Year')  # Field name made lowercase.
    pono = models.IntegerField(db_column='Pono')  # Field name made lowercase.
    pdcref = models.CharField(db_column='Pdcref', max_length=50)  # Field name made lowercase.
    supplier = models.CharField(db_column='Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    fabricdescription = models.CharField(db_column='FabricDescription', max_length=35, blank=True, null=True)  # Field name made lowercase.
    colour = models.CharField(db_column='Colour', max_length=50, blank=True, null=True)  # Field name made lowercase.
    dia = models.CharField(db_column='Dia', max_length=35, blank=True, null=True)  # Field name made lowercase.
    gsm = models.IntegerField()
    rlno = models.IntegerField()
    ll = models.CharField(max_length=50, blank=True, null=True)
    weight = models.DecimalField(db_column='Weight', max_digits=18, decimal_places=3)  # Field name made lowercase.
    mills = models.CharField(db_column='Mills', max_length=35, blank=True, null=True)  # Field name made lowercase.
    mainimagepath = models.CharField(db_column='filnam', max_length=50, blank=True, null=True)  # Field name made lowercase.
    
    class Meta:
        managed = False
        db_table = 'cora_RollCheck'



class Coraemp(models.Model):
    code = models.IntegerField(primary_key=True)
    date = models.CharField(db_column='Date', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    employee = models.CharField(db_column='Employee', max_length=100, blank=True, null=True)  # Field name made lowercase.
    category = models.CharField(db_column='Category', max_length=50, blank=True, null=True)  # Field name made lowercase.
    photo = models.CharField(db_column='photo', max_length=100, blank=True, null=True)  # Field name made lowercase.
    class Meta:
        managed = False
        db_table = 'coraemp'


class EmpDetails(models.Model):
    machine_id = models.IntegerField(db_column='Machine_id', blank=True, null=True)  # Field name made lowercase.
    r_code = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    r_emp = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    h_code = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    h_emp = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    sl = models.AutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'Emp_details1'



class TBuyer(models.Model):
    buyerid = models.IntegerField(db_column='BuyerID', primary_key=True)  # Field name made lowercase.
    buyername = models.CharField(db_column='BuyerName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    orderno = models.CharField(db_column='OrderNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    guid = models.CharField(db_column='Guid', max_length=36, blank=True, null=True)  # Field name made lowercase.
    refresh = models.CharField(db_column='Refresh', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'T_Buyer'

   
class TOrder(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    orderno = models.CharField(db_column='OrderNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    fabname = models.CharField(db_column='Fabname', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    buyerid = models.ForeignKey('TBuyer', models.DO_NOTHING, db_column='buyerid', blank=True, null=True)
    mcategory = models.CharField(db_column='Mcategory', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    guid = models.CharField(db_column='Guid', max_length=36, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'T_order'

#CoraRoll
class Corarlck1(models.Model):
    dt = models.DateField()
    rlno = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', primary_key=True)
    hole = models.CharField(blank=True, null=True)
    setoff = models.CharField(blank=True, null=True)
    needle_line = models.CharField(blank=True, null=True)
    oil_line = models.CharField(blank=True, null=True)
    oil_drops = models.CharField(db_column='Oil_drops', blank=True, null=True)  # Field name made lowercase.
    remark = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    poovari = models.CharField(blank=True, null=True)
    yarn_mistake = models.CharField(blank=True, null=True)
    lycra_cut = models.CharField(blank=True, null=True)
    yarn_uneven = models.CharField(blank=True, null=True)
    neps = models.CharField(blank=True, null=True)
    empid = models.IntegerField(blank=True, null=True)
    timer = models.CharField(db_column='Timer', blank=True, null=True) 
    dia = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    na_holes = models.CharField(blank=True, null=True)
    m12 = models.CharField(blank=True, null=True)
    loop_len = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    image = models.CharField(max_length=500, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    submit = models.BooleanField(default=False) 
    
    class Meta:
        managed = False
        db_table = 'CoraRlck1'
