# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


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
    lz_no = models.IntegerField(db_column='LZ_No', blank=True, null=True)  # Field name made lowercase.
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
    ra_tax_amount = models.DecimalField(db_column='RA_Tax Amount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_nontaxableocamount = models.DecimalField(db_column='RA_NonTaxableOCAmount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    ra_billvalue = models.DecimalField(db_column='RA_BillValue', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase.
    ra_t_debit = models.DecimalField(db_column='RA_T.Debit', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_tds_deducted_amount = models.DecimalField(db_column='RA_TDS Deducted Amount', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    ra_bill_pass_value = models.DecimalField(db_column='RA_Bill Pass Value', max_digits=19, decimal_places=4, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters.
    lz_isauthorized_field = models.CharField(db_column='LZ_isAuthorized?', max_length=13, blank=True, null=True)  # Field name made lowercase. Field renamed to remove unsuitable characters. Field renamed because it ended with '_'.
    lz_incharge = models.CharField(db_column='LZ_Incharge', max_length=35, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Bill_mdapprove'
