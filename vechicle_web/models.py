from django.db import models

# Create your models here.
class contactDB(models.Model):
    Your_Name = models.CharField(max_length=100,null=True,blank=True)
    Your_Email = models.CharField(max_length=100,null=True,blank=True)
    Your_Phone = models.CharField(max_length=100,null=True,blank=True)
    Subject = models.CharField(max_length=100,null=True,blank=True)
    Message = models.TextField(max_length=500,null=True,blank=True)


class BookingDB(models.Model):
    Full_Name = models.CharField(max_length=100,null=True,blank=True)
    Email_Address = models.CharField(max_length=100,null=True,blank=True)
    Phone_Number = models.CharField(max_length=100,null=True,blank=True)
    Brand_Name = models.CharField(max_length=100,null=True,blank=True)
    Model_Name = models.CharField(max_length=100,null=True,blank=True)
    Car_Type = models.CharField(max_length=100,null=True,blank=True)
    Fuel_Type = models.CharField(max_length=100,null=True,blank=True)
    Colour = models.CharField(max_length=100,null=True,blank=True)
    Registration_Number = models.CharField(max_length=100,null=True,blank=True)
    Kilometers = models.CharField(max_length=100,null=True,blank=True)
    Service_Type = models.CharField(max_length=100,null=True,blank=True)
    Date = models.DateField(null=True,blank=True)

class User_registrationDB(models.Model):
    Username = models.CharField(max_length=100,null=True,blank=True)
    Email = models.EmailField(null=True, blank=True)
    Password = models.CharField(max_length=100,null=True,blank=True)
    Confirm_password = models.CharField(max_length=100,null=True,blank=True)
