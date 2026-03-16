from django.shortcuts import render,redirect
from vechicle_web.models import *
from vehicle_app.models import *

# Create your views here.
def index(request):
    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def services(request):
    services=add_servicesDB.objects.all()

    return render(request, 'services.html', context={'services':services})
def contact(request):
    return render(request, 'contact.html')

def save_contact(request):
    if request.method == "POST":
        Your_Name=request.POST.get('name')
        Your_Email=request.POST.get('email')
        Your_Phone=request.POST.get('phone')
        Subject=request.POST.get('subject')
        Message=request.POST.get('message')

        obj1=contactDB(Your_Name=Your_Name,Your_Email=Your_Email,Your_Phone=Your_Phone,
                       Subject=Subject,Message=Message)
        obj1.save()
        return redirect('contact')

def booking(request):
    # brand=add_brandDB.objects.all()
    # model=add_car_modelDB.objects.all()
    return render(request, 'booking.html',)

def save_booking(request):
    if request.method == "POST":
        Full_Name=request.POST.get('name')
        Email_Address=request.POST.get('email')
        Phone_Number=request.POST.get('phone')
        Brand_Name=request.POST.get('brand')
        Model_Name=request.POST.get('model')
        Car_Type=request.POST.get('type')
        Fuel_Type=request.POST.get('fuel')
        Colour=request.POST.get('colour')
        Registration_Number=request.POST.get('reg')
        Kilometers=request.POST.get('km')
        Service_Type=request.POST.get('service')
        Date=request.POST.get('date')

        booking=BookingDB(Full_Name=Full_Name,Email_Address=Email_Address,Phone_Number=Phone_Number,
                          Brand_Name=Brand_Name,Model_Name=Model_Name,Car_Type=Car_Type,Fuel_Type=Fuel_Type,
                          Colour=Colour,Registration_Number=Registration_Number,Kilometers=Kilometers,Service_Type=Service_Type,Date=Date)
        booking.save()
        return redirect('booking')
def signup(request):
    return render(request, 'signup.html')
# def save_signup(request):
#     if request.method == "POST":
#         Username = request.POST.get('Username')
#         Password = request.POST.get('Password')
#         Confirm_password=request.POST.get('Confirm_password')
#         Email=request.POST.get('Email')
#         objreg=User_registrationDB(Username=Username,Password=Password,Confirm_password=Confirm_password, Email=Email)
#         objreg.save()
#         return redirect('signup')

from django.shortcuts import render, redirect
from .models import User_registrationDB

def signup(request):
    return render(request, 'signup.html')


# def save_signup(request):
#
#     if request.method == "POST":
#         Username = request.POST.get('Username')
#         Email = request.POST.get('Email')
#         Password = request.POST.get('Password')
#         Confirm_password = request.POST.get('Confirm_Password')
#         if User_registrationDB.objects.filter(Username=Username).exists():
#             return redirect('signup')
#         else:
#
#             objreg = User_registrationDB(
#             Username=Username,
#             Email=Email,
#             Password=Password,
#             Confirm_password=Confirm_password,
#
#         )
#         objreg.save()
#
#         return redirect('signup')
#     return redirect('signup')
# def user_login(request):
#     if request.method == "POST":
#         Username = request.POST.get('username')

def filtered(request,serv_name):
    service=add_servicesDB.objects.filter(Service_Name=serv_name)
    return render(request, 'filtered.html', context={'services':service})


