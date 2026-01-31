# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AccessoryInwardPending(models.Model):
    no = models.IntegerField(db_column='No')  # Field name made lowercase.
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
