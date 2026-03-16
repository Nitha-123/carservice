from django.db import models

# Create your models here.
class add_serviceDB(models.Model):
    Center_Name=models.CharField(max_length=100,null=True,blank=True)
    Location=models.CharField(max_length=100,null=True,blank=True)
    Phone_Number=models.CharField(max_length=100,null=True,blank=True)
    Email=models.CharField(max_length=100,null=True,blank=True)
    Image=models.ImageField(upload_to='cs_image',null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)


class add_servicesDB(models.Model):
    Service_Name=models.CharField(max_length=100,null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)
    Price=models.IntegerField(max_length=100,null=True,blank=True)

class add_brandDB(models.Model):
    Brand_Name=models.CharField(max_length=100,null=True,blank=True)
    Brand_Image=models.ImageField(upload_to='cs_image',null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)

class add_car_modelDB(models.Model):
    Brand_Name=models.CharField(max_length=100,null=True,blank=True)
    Car_Model_Name=models.CharField(max_length=100,null=True,blank=True)
    Description=models.CharField(max_length=100,null=True,blank=True)
    Color=models.CharField(max_length=100,null=True,blank=True)
    Fuel_Type=models.CharField(max_length=100,null=True,blank=True)

