from django.db import models

# Create your models here.
class AttUnt(models.Model):
    rowno = models.BigIntegerField(db_column='RowNo',primary_key=True)  # Field name made lowercase.
    dt = models.DateTimeField(blank=True, null=True)
    dept = models.CharField(db_column='DEPT', max_length=50, blank=True, null=True)  # Field name made lowercase.
    onroll = models.IntegerField(blank=True, null=True)
    tail_onr = models.IntegerField(blank=True, null=True)
    ntail_onr = models.IntegerField(blank=True, null=True)
    present = models.IntegerField(blank=True, null=True)
    tailor = models.IntegerField(blank=True, null=True)
    n_tailor = models.IntegerField(blank=True, null=True)
    absent = models.IntegerField(blank=True, null=True)
    tabsent = models.IntegerField(blank=True, null=True)
    ntabsent = models.IntegerField(blank=True, null=True)
    le = models.IntegerField(blank=True, null=True)
    tlv = models.IntegerField(blank=True, null=True)
    ntlv = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vue_att_unt'

class Holiday(models.Model):
    dt = models.DateTimeField(blank=True, null=True)
    descr = models.CharField(max_length=150, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    ty = models.CharField(max_length=10, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Holiday'
    

class EmbAbsetnt(models.Model):
    rowno = models.BigIntegerField(db_column='RowNo', primary_key=True)  # Field name made lowercase.
    photo = models.CharField(max_length=400, blank=True, null=True)
    category = models.CharField(db_column='Category', max_length=50, blank=True, null=True)  # Field name made lowercase.
    dept = models.CharField(max_length=50, blank=True, null=True)
    dt = models.DateTimeField(blank=True, null=True)
    code = models.IntegerField(blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    s = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vue_emb_absetnt'

class LabAtt(models.Model):
    rowno = models.BigIntegerField(db_column='RowNo', primary_key=True)  # Field name made lowercase.
    code_emb_attendance_fact = models.IntegerField(db_column='code emb attendance fact', blank=True, null=True)  # Field renamed to remove unsuitable characters.
    date = models.DateTimeField(blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    dept = models.CharField(max_length=50, blank=True, null=True)
    category = models.CharField(db_column='Category', max_length=50, blank=True, null=True)  # Field name made lowercase.
    intime = models.DateTimeField(blank=True, null=True)
    outtime = models.DateTimeField(blank=True, null=True)
    emppic = models.CharField(db_column='Emppic', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    img = models.CharField(max_length=53, blank=True, null=True)
    con_code_name_in_out = models.CharField(db_column='Con_Code_name_in_out', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    rel_code_name = models.CharField(db_column='Rel_code_name', max_length=112, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'lab_att'

class StaffAtt(models.Model):
    code_emb_attendance_fact = models.IntegerField(db_column='code emb attendance fact', blank=True, null=True)  # Field renamed to remove unsuitable characters.
    date = models.DateTimeField(blank=True, null=True)
    dept = models.CharField(max_length=70, blank=True, null=True)
    name = models.CharField(max_length=70, blank=True, null=True)
    intime = models.DateTimeField(blank=True, null=True)
    outtime = models.DateTimeField(blank=True, null=True)
    emppic = models.CharField(db_column='Emppic', max_length=8000, blank=True, null=True)  # Field name made lowercase.
    img = models.CharField(max_length=53, blank=True, null=True)
    con_code_name_in_out = models.CharField(db_column='Con_Code_name_in_out', max_length=4000, blank=True, null=True)  # Field name made lowercase.
    rel_code_name = models.CharField(db_column='Rel_code_name', max_length=82, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'staff_att'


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
    # o_buyer = models.CharField(db_column='o_Buyer', max_length=40, blank=True, null=True)  # Field name made lowercase.
    # stylename = models.CharField(db_column='StyleName', max_length=50)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'vue_overall1'


class BillAge(models.Model):
    no = models.IntegerField(db_column='No',primary_key=True)  # Field name made lowercase.
    edate = models.DateTimeField(db_column='EDate')  # Field name made lowercase.
    billdate = models.DateTimeField(db_column='BillDate')  # Field name made lowercase.
    billno = models.CharField(db_column='BillNo', max_length=63, blank=True, null=True)  # Field name made lowercase.
    narration = models.CharField(max_length=255, blank=True, null=True)
    username = models.CharField(db_column='Username', max_length=35, blank=True, null=True)  # Field name made lowercase.
    module = models.CharField(db_column='Module', max_length=50, blank=True, null=True)  # Field name made lowercase.
    company = models.CharField(db_column='Company', max_length=12, blank=True, null=True)  # Field name made lowercase.
    ageing = models.IntegerField(db_column='Ageing', blank=True, null=True)  # Field name made lowercase.
    suppliers = models.CharField(db_column='Suppliers', max_length=35, blank=True, null=True)  # Field name made lowercase.
    employees = models.CharField(db_column='Employees', max_length=35, blank=True, null=True)  # Field name made lowercase.
    amount = models.DecimalField(db_column='Amount', max_digits=19, decimal_places=4)  # Field name made lowercase.
    billpassed = models.SmallIntegerField(db_column='BillPassed')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'bill_age'

    

class ResignDtls(models.Model):
    slno = models.BigIntegerField(db_column='SlNo',primary_key=True)  # Field name made lowercase.
    code = models.IntegerField()
    photo = models.CharField(max_length=400, blank=True, null=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=50, blank=True, null=True)
    dept = models.CharField(max_length=50, blank=True, null=True)
    category = models.CharField(db_column='Category', max_length=50, blank=True, null=True)  # Field name made lowercase.
    joindt = models.DateTimeField(db_column='JoinDt', blank=True, null=True)  # Field name made lowercase.
    resigndt = models.DateTimeField(db_column='resignDt', blank=True, null=True)  # Field name made lowercase.
    days_worked = models.IntegerField(db_column='Days_Worked', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'vue_resign_Dtls'




class Empjoin(models.Model):
    id = models.BigIntegerField(db_column='ID', primary_key=True)  # Field name made lowercase.
    code = models.IntegerField()
    name = models.CharField(max_length=100, blank=True, null=True)
    mobile = models.CharField(max_length=50, blank=True, null=True)
    photo = models.CharField(max_length=400, blank=True, null=True)
    category = models.CharField(db_column='Category', max_length=50, blank=True, null=True)  # Field name made lowercase.
    joindt = models.DateTimeField(db_column='JoinDt', blank=True, null=True)  # Field name made lowercase.
    dept = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vue_empjoin'




class AttStaff(models.Model):
    rowno = models.BigIntegerField(db_column='RowNo', blank=True, null=True)  # Field name made lowercase.
    dt = models.DateTimeField(db_column='Dt', blank=True, null=True)  # Field name made lowercase.
    dept = models.CharField(max_length=70, blank=True, null=True)
    onroll = models.IntegerField(blank=True, null=True)
    present = models.IntegerField(blank=True, null=True)
    leave = models.IntegerField(blank=True, null=True)
    absent = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vue_att_staff'

class StaffAbsent(models.Model):
    rowno = models.BigIntegerField(db_column='RowNo', primary_key=True)  # Field name made lowercase.
    photo = models.CharField(max_length=400, blank=True, null=True)
    wunit = models.CharField(max_length=70, blank=True, null=True)
    dt = models.DateTimeField(blank=True, null=True)
    code = models.IntegerField(blank=True, null=True)
    name = models.CharField(max_length=70)
    s = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'vue_staff_absent'



class BillPass(models.Model):
    no = models.IntegerField(db_column='No', primary_key=True)  # Field name made lowercase.
    edate = models.DateTimeField(db_column='EDate', blank=True, null=True)  # Field name made lowercase.
    billdate = models.DateTimeField(db_column='BillDate')  # Field name made lowercase.
    billno = models.CharField(db_column='BillNo', max_length=63, blank=True, null=True)  # Field name made lowercase.
    billno1 = models.CharField(max_length=50)
    paymentdate = models.DateTimeField(blank=True, null=True)
    daysbetweenbillandpayment = models.IntegerField(db_column='DaysBetweenBillAndPayment', blank=True, null=True)  # Field name made lowercase.
    module1 = models.CharField(db_column='Module1', max_length=50, blank=True, null=True)  # Field name made lowercase.
    paymentstatus = models.CharField(db_column='PaymentStatus', max_length=6, blank=True, null=True)  # Field name made lowercase.
    ageing = models.IntegerField(db_column='Ageing', blank=True, null=True)  # Field name made lowercase.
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
        db_table = 'Bill_pass'

class BillMdapprove(models.Model):
    billpaid = models.SmallIntegerField(db_column='BillPaid')  # Field name made lowercase.
    billpassed = models.SmallIntegerField(db_column='BillPassed')  # Field name made lowercase.
    lz_module_name11 = models.CharField(db_column='LZ_Module Name11', max_length=255, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    username = models.CharField(db_column='Username', max_length=35, blank=True, null=True)  # Field name made lowercase.
    company_name = models.CharField(db_column='Company_Name', max_length=50, blank=True, null=True)  # Field name made lowercase.
    billno = models.CharField(max_length=50)
    billno1 = models.CharField(db_column='Billno1', max_length=63, blank=True, null=True)  # Field name made lowercase.
    supplier = models.CharField(db_column='Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    edate = models.DateTimeField(db_column='EDate')  # Field name made lowercase.
    billdate = models.DateTimeField(db_column='BillDate')  # Field name made lowercase.
    mdapproval = models.CharField(db_column='MDApproval', max_length=12, blank=True, null=True)  # Field name made lowercase.
    lz_module_name1 = models.CharField(db_column='LZ_Module Name1', max_length=50, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    field_rowdata = models.IntegerField(db_column='_ROWDATA', blank=True, null=True)  # Field name made lowercase. Field renamed because it started with '_'.
    lz_no = models.IntegerField(db_column='LZ_No', primary_key=True)  # Field name made lowercase.
    mdapproval1 = models.CharField(db_column='MDApproval1', max_length=12, blank=True, null=True)  # Field name made lowercase.
    supplier1 = models.CharField(db_column='Supplier1', max_length=1, blank=True, null=True)  # Field name made lowercase.
    hz_version = models.IntegerField(db_column='HZ_Version', blank=True, null=True)  # Field name made lowercase.
    le_date = models.DateTimeField(db_column='LE_Date', blank=True, null=True)  # Field name made lowercase.
    lz_reference = models.CharField(db_column='LZ_Reference', max_length=50, blank=True, null=True)  # Field name made lowercase.
    lz_beno = models.IntegerField(db_column='LZ_BENo', blank=True, null=True)  # Field name made lowercase.
    le_bedate = models.DateTimeField(db_column='LE_BEDate', blank=True, null=True)  # Field name made lowercase.
    lz_module_name = models.IntegerField(db_column='LZ_Module Name', blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_supplier = models.CharField(db_column='LZ_Supplier', max_length=35, blank=True, null=True)  # Field name made lowercase.
    lz_billno = models.CharField(db_column='LZ_BillNo', max_length=50, blank=True, null=True)  # Field name made lowercase.
    le_billdate = models.DateTimeField(db_column='LE_BillDate', blank=True, null=True)  # Field name made lowercase.
    ra_assessable_amount = models.DecimalField(db_column='RA_Assessable Amount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_taxableocamount = models.DecimalField(db_column='RA_TaxableOCAmount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    # ra_tax_amount = models.DecimalField(db_column='RA_Tax Amount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_nontaxableocamount = models.DecimalField(db_column='RA_NonTaxableOCAmount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    ra_billvalue = models.DecimalField(db_column='RA_BillValue', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    # ra_t_debit = models.DecimalField(db_column='RA_T.Debit', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_tds_deducted_amount = models.DecimalField(db_column='RA_TDS Deducted Amount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_bill_pass_value = models.DecimalField(db_column='RA_Bill Pass Value', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_isauthorized_field = models.CharField(db_column='LZ_isAuthorized?', max_length=13, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    lz_incharge = models.CharField(db_column='LZ_Incharge', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Bill_mdapprove'

    

class Empwisesal(models.Model):
    dept = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    code = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    wrkunit = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    curwrkunit = models.CharField(db_column='CurWrkUnit', max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)  # Field name made lowercase.
    photo = models.CharField(max_length=400, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    mcategory = models.CharField(max_length=50, db_collation='SQL_Latin1_General_CP1_CI_AS', blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'EmpwiseSal'
