
from django.db import models

# Create your models here.

class TrsCdelPcs1(models.Model):
    id = models.IntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    dt = models.DateTimeField(db_column='Dt')  # Field name made lowercase.
    unitid = models.IntegerField(db_column='UnitID')  # Field name made lowercase.
    jobno = models.CharField(db_column='JobNo', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    tbid = models.IntegerField(db_column='TBID')  # Field name made lowercase.
    lcid = models.IntegerField(db_column='LcID')  # Field name made lowercase.
    totmastbdl = models.IntegerField(db_column='TotMastBdl')  # Field name made lowercase.
    totweight = models.DecimalField(db_column='Totweight', max_digits=18, decimal_places=3)  # Field name made lowercase.
    totbdl = models.IntegerField(db_column='Totbdl')  # Field name made lowercase.
    totpcs = models.IntegerField(db_column='Totpcs')  # Field name made lowercase.
    del_remarks = models.CharField(db_column='Del_Remarks', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    vechno = models.CharField(db_column='Vechno', max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS')  # Field name made lowercase.
    ordsamid = models.IntegerField(db_column='OrdSamID')  # Field name made lowercase.
    cut_old = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'trs_cdel_pcs1'



class MasUnit(models.Model):
    unitcode = models.IntegerField(db_column='Unitcode', primary_key=True)  
    unitname = models.CharField(db_column='UnitName', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    add1 = models.CharField(db_column='Add1', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    add2 = models.CharField(db_column='Add2', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    add3 = models.CharField(db_column='Add3', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    place = models.CharField(db_column='Place', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    phone = models.CharField(db_column='Phone', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    tinno = models.CharField(db_column='Tinno', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    cstno = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    shortname = models.CharField(db_column='ShortName', max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    login = models.CharField(max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    companyid = models.IntegerField(blank=True, null=True)
    faxno = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    essunit = models.CharField(db_column='Essunit', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    outsideunit = models.CharField(db_column='OUTSIDEUNIT', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    port = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    ty = models.CharField(max_length=3, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    short = models.CharField(max_length=3, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    dispid = models.IntegerField(blank=True, null=True)
    pe = models.CharField(max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    fabgdwn = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    div = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    staff = models.CharField(max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Mas_Unit'


# class TrsCdelPcs21(models.Model):
#     id = models.IntegerField(db_column='ID')
#     mbundid = models.IntegerField(db_column='MBundID')
#     mbappr = models.IntegerField()
#     sl = models.AutoField(primary_key=True)

#     class Meta:
#         managed = False
#         db_table = 'trs_cdel_pcs21'

class TrsCdelPcs21(models.Model):
    # pk = models.CompositePrimaryKey('ID', 'MBundID')
    id = models.IntegerField(db_column='ID')  # Field name made lowercase.
    mbundid = models.IntegerField(db_column='MBundID')  # Field name made lowercase.
    mbappr = models.IntegerField(blank=True, null=True)
    sl = models.AutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'trs_cdel_pcs2'


class Unituser(models.Model):

    UNIT_CHOICES = [
        ("Unit-1", "Unit-1"),
        ("Unit-2", "Unit-2"),
        ("Unit-3", "Unit-3"),
        ("Unit-4", "Unit-4"),
        ("Unit-5", "Unit-5"),
    ]

    unit_name = models.CharField(max_length=20, choices=UNIT_CHOICES)
    user_id = models.CharField(max_length=10)
    password = models.CharField(max_length=10)



class MasTopbottom(models.Model):
    topbottom_des = models.CharField(db_column='TopBottom_des', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    topbottom_id = models.IntegerField(db_column='TopBottom_id', primary_key=True)  # Field name made lowercase.
    act = models.CharField(max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    sl = models.IntegerField(blank=True, null=True)
    ty = models.CharField(db_column='TY', max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Mas_TopBottom'



class VueDyeingRatenew(models.Model):
    rowno = models.BigIntegerField(db_column='RowNo', primary_key=True)  # Field name made lowercase.
    prs = models.CharField(max_length=35)
    clr = models.CharField(max_length=50, blank=True, null=True)
    date = models.DateTimeField(db_column='Date')  # Field name made lowercase.
    supplier = models.CharField(max_length=35, blank=True, null=True)
    no = models.IntegerField(db_column='No')  # Field name made lowercase.
    orderno = models.CharField(db_column='OrderNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    fabric = models.CharField(max_length=35)
    rolls = models.IntegerField(blank=True, null=True)
    wgt = models.DecimalField(max_digits=38, decimal_places=4, blank=True, null=True)
    lotno = models.SmallIntegerField(db_column='LotNo', blank=True, null=True)  # Field name made lowercase.
    mdapprovedrate = models.DecimalField(db_column='MDApprovedRate', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    red = models.IntegerField(db_column='Red', blank=True, null=True)  # Field name made lowercase.
    green = models.IntegerField(db_column='Green', blank=True, null=True)  # Field name made lowercase.
    blue = models.IntegerField(db_column='Blue', blank=True, null=True)  # Field name made lowercase.


    class Meta:
        managed = False
        db_table = 'vue_dyeing_ratenew'



class OrdOrderOms11(models.Model):
    fdt = models.DateTimeField(db_column='FDt', blank=True, null=True)  # Field name made lowercase.
    slno = models.BigIntegerField(blank=True, null=True)
    production_type_inside_outside = models.CharField(db_column='Production_type_Inside_Outside', max_length=7, blank=True, null=True)  # Field name made lowercase.
    buyer = models.CharField(db_column='Buyer', max_length=40, blank=True, null=True)  # Field name made lowercase.
    prod_unit = models.CharField(db_column='Prod_unit', max_length=35, blank=True, null=True)  # Field name made lowercase.
    quantity = models.IntegerField(db_column='Quantity', blank=True, null=True)  # Field name made lowercase.
    date = models.CharField(db_column='Date', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    merch = models.CharField(db_column='Merch', max_length=35, blank=True, null=True)  # Field name made lowercase.
    orderno = models.CharField(db_column='OrderNo', max_length=50, primary_key=True)  # Field name made lowercase.
    mainimagepath = models.CharField(db_column='MainImagePath', max_length=511, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Ord_Order_Oms11'



class calendar_job(models.Model):
    UNIT_CHOICES = [(i, f"Unit {i}") for i in range(1, 6)]

    unit = models.IntegerField(choices=UNIT_CHOICES)
    lines = models.CharField(max_length=50)  # L1,L2,L3 or ALL
    job_no = models.CharField(max_length=50)
    product = models.CharField(max_length=100)
    color = models.CharField(max_length=50)
    total_qty = models.IntegerField()
    from_date = models.DateField()
    day1 = models.CharField(max_length=50)
    day2 = models.CharField(max_length=50)
    day3 = models.CharField(max_length=50)
    finishing_day = models.IntegerField()
    finish_date = models.DateField(null=True, blank=True)
    leave_dates = models.CharField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.job_no
    class Meta:
        managed = False
        db_table = 'calendar_job'

##################### Accounts Email Model ########################

class Advancereq(models.Model):
    entryno = models.IntegerField(db_column='Entryno')  
    dt = models.DateTimeField()
    empid = models.IntegerField(db_column='Empid')  
    amt = models.DecimalField(db_column='Amt', max_digits=18, decimal_places=2)  
    remarks = models.CharField(max_length=80, db_collation='SQL_Latin1_General_CP1_CI_AS')
    smon = models.CharField(max_length=2, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    syear = models.IntegerField(blank=True, null=True)
    elig = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    sl = models.AutoField(primary_key=True)
    status = models.CharField(max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    status_dt = models.DateTimeField(blank=True, null=True)
    comments = models.CharField(max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    mail_sent = models.BooleanField(default=False)

    class Meta:
        managed = False
        db_table = 'ladvreq'
        
        # db_table = 'AdvanceReq'   
        
          
###################### Accounts Email Model End #####################


##################### Employee Resign Model ########################

class HrWrkdtlsnew(models.Model):
    monthlysalary = models.CharField(db_column='MonthlySalary', max_length=1, blank=True, null=True)  # Field name made lowercase.
    esino = models.CharField(max_length=50, blank=True, null=True)
    pfno = models.CharField(max_length=50, blank=True, null=True)
    status1 = models.CharField(db_column='Status1', max_length=13, blank=True, null=True)  # Field name made lowercase.
    dept_category_unit_pcategory = models.CharField(db_column='Dept_Category_Unit_Pcategory', max_length=214, blank=True, null=True)  # Field name made lowercase.
    con_sc_astaff = models.CharField(max_length=6, blank=True, null=True)
    picpen = models.CharField(db_column='Picpen', max_length=9)  # Field name made lowercase.
    tasstaff = models.CharField(max_length=3, blank=True, null=True)
    photo = models.CharField(max_length=400, blank=True, null=True)
    mcategory = models.CharField(max_length=50, blank=True, null=True)
    con_name_mcate = models.CharField(db_column='Con_name_mcate', max_length=151, blank=True, null=True)  # Field name made lowercase.
    empty = models.CharField(db_column='Empty', max_length=50, blank=True, null=True)  # Field name made lowercase.
    prab = models.CharField(max_length=7)
    filnam = models.CharField(db_column='FILNAM', max_length=44, blank=True, null=True)  # Field name made lowercase.
    emppic = models.CharField(db_column='Emppic', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    prate = models.IntegerField(db_column='Prate')  # Field name made lowercase.
    trn = models.CharField(db_column='Trn', max_length=1)  # Field name made lowercase.
    sl = models.IntegerField(blank=True, null=True)
    sc = models.CharField(max_length=2)
    dept = models.CharField(max_length=70, blank=True, null=True)
    prs = models.CharField(db_column='PRS', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    code = models.IntegerField(primary_key=True)
    category = models.CharField(db_column='Category', max_length=70, blank=True, null=True)  # Field name made lowercase.
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=50, blank=True, null=True)
    intercom = models.CharField(max_length=50, blank=True, null=True)
    hostel = models.CharField(db_column='Hostel', max_length=50, blank=True, null=True)  # Field name made lowercase.
    roomdtls = models.CharField(db_column='Roomdtls', max_length=50, blank=True, null=True)  # Field name made lowercase.
    orissa = models.CharField(max_length=3, blank=True, null=True)
    bank = models.CharField(db_column='Bank', max_length=200, blank=True, null=True)  # Field name made lowercase.
    accountdetails = models.CharField(db_column='Accountdetails', max_length=200, blank=True, null=True)  # Field name made lowercase.
    grp2 = models.IntegerField(blank=True, null=True)
    qualification = models.CharField(db_column='Qualification', max_length=50, blank=True, null=True)  # Field name made lowercase.
    pftype = models.CharField(max_length=10, blank=True, null=True)
    accountdetails1 = models.CharField(db_column='Accountdetails1', max_length=200, blank=True, null=True)  # Field name made lowercase.
    attach = models.CharField(max_length=1550, blank=True, null=True)
    contract_des = models.CharField(max_length=50)
    curwrkunit = models.CharField(db_column='CurWrkUnit', max_length=70, blank=True, null=True)  # Field name made lowercase.
    inch = models.CharField(max_length=3)
    sex = models.CharField(max_length=1, blank=True, null=True)
    nattgrp = models.CharField(max_length=20, blank=True, null=True)
    salary = models.DecimalField(db_column='Salary', max_digits=18, decimal_places=2, blank=True, null=True)  # Field name made lowercase.
    inspection = models.CharField(db_column='INSPECTION', max_length=3, blank=True, null=True)  # Field name made lowercase.
    empprs = models.CharField(db_column='Empprs', max_length=80)  # Field name made lowercase.
    skilled = models.CharField(max_length=10)
    aempwatch = models.CharField(max_length=3)
    joindt = models.DateTimeField(db_column='JoinDt', blank=True, null=True)  # Field name made lowercase.
    tc = models.CharField(max_length=20, blank=True, null=True)
    createdby = models.DateTimeField(blank=True, null=True)
    modifiedby = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'HR_WrkDtlsNew'

class Employeeresigndtls(models.Model):
    sl = models.IntegerField(primary_key=True)
    code = models.IntegerField()
    date = models.DateTimeField()
    mail_sent = models.BooleanField(default=False)
    staff_emp = models.CharField(max_length=1, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'EmployeeResignDtls'
        # db_table = 'dupl_emp_lab_st'

    hrwrkdtlsnew = models.ForeignObject(
        HrWrkdtlsnew,
        from_fields=['code'],
        to_fields=['code'],
        on_delete=models.DO_NOTHING,
        related_name='resignations'
    )


##################### Employee Resign Model End ########################