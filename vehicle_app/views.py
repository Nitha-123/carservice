from django.shortcuts import render,redirect
from vehicle_app.models import *
from django.utils.datastructures import MultiValueDictKeyError
from django.core.files.storage import FileSystemStorage

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from vechicle_web.models import contactDB,BookingDB
from django.contrib.auth.models import User


def dashboard(request):
    return render(request, 'dashboard.html')

def add_service_center(request):
    return render(request, 'add_service_center.html')
def save_service_center(request):
    if request.method == 'POST':
        Center_Name=request.POST.get('name')
        Location=request.POST.get('location')
        Phone_Number=request.POST.get('phone')
        Email=request.POST.get('email')
        image=request.FILES['image']
        Description=request.POST.get('description')

        obj1=add_serviceDB(Center_Name=Center_Name,Location=Location,Phone_Number=Phone_Number,
                           Email=Email,Image=image,Description=Description)
        obj1.save()
    return redirect(add_service_center)



def view_service_center(request):
    data=add_serviceDB.objects.all()
    return render(request, 'view_service_center.html',{'data':data})


def edit_service_center(request,cs_id):
    cs=add_serviceDB.objects.get(id=cs_id)
    return render(request, 'edit_service_center.html',{'cs':cs})

def update_service_center(request,cs_id):
    if request.method == 'POST':
        Center_Name = request.POST.get('name')
        Location = request.POST.get('location')
        Phone_Number = request.POST.get('phone')
        Email = request.POST.get('email')

        try:
            img=request.FILES['image']
            fs=FileSystemStorage()
            file1=fs.save(img.name,img)

        except MultiValueDictKeyError:
            file1=add_serviceDB.objects.get(id=cs_id).Image
        Description = request.POST.get('description')

        add_serviceDB.objects.filter(id=cs_id).update(Center_Name=Center_Name,Location=Location,
                                                      Phone_Number=Phone_Number,Email=Email,Image=file1,
                                                      Description=Description)

        return redirect(view_service_center)



def delete_service_center(request,cs_id):
    service=add_serviceDB.objects.filter(id=cs_id)
    service.delete()
    return redirect(view_service_center)

# ///////////////////////////////////////////////////////////////////////////////////////////////////////////

def add_brand(request):
    return render(request, 'add_brand.html')

def save_brand(request):
    if request.method == 'POST':
        Brand_Name=request.POST.get('name')
        Brand_Image=request.FILES['image']
        Description=request.POST.get('description')

        obj2=add_brandDB(Brand_Name=Brand_Name,Brand_Image=Brand_Image,Description=Description)
        obj2.save()
    return redirect('add_brand')
def view_brand(request):
    view=add_brandDB.objects.all()
    return render(request, 'view_brand.html',{'view':view})

def edit_brand(request,ab_id):
    ab=add_brandDB.objects.get(id=ab_id)
    return render(request, 'edit_brand.html',{'ab':ab})

def update_brand(request,ab_id):
    if request.method == 'POST':
        Brand_Name=request.POST.get('name')
        try:
            img=request.FILES['image']
            fs=FileSystemStorage()
            file2=fs.save(img.name,img)

        except MultiValueDictKeyError:
            file2=add_brandDB.objects.get(id=ab_id).Brand_Image

        Description = request.POST.get('description')
        add_brandDB.objects.filter(id=ab_id).update(Brand_Name=Brand_Name,Brand_Image=file2,Description=Description)
        return redirect(view_brand)

def delete_brand(request,ab_id):
    brand=add_brandDB.objects.filter(id=ab_id)
    brand.delete()
    return redirect(view_brand)

# //////////////////////////////////////////////////////////////////////////////////////////////////

def add_services(request):
    return render(request, 'add_services.html')
def save_services(request):
    if request.method == 'POST':
        Service_Name=request.POST.get('name')
        Description=request.POST.get('description')
        Price=request.POST.get('price')

        obj3=add_servicesDB(Service_Name=Service_Name,Description=Description,Price=Price)
        obj3.save()

    return redirect('add_services')

def view_services(request):
    services=add_servicesDB.objects.all()
    return render(request, 'view_services.html',{'services':services})

def edit_services(request,s_id):
    service=add_servicesDB.objects.get(id=s_id)
    return render(request, 'edit_services.html',{'service':service})

def update_services(request,s_id):
    if request.method == 'POST':
        Service_Name=request.POST.get('name')
        Description=request.POST.get('description')
        Price=request.POST.get('price')

        add_servicesDB.objects.filter(id=s_id).update(Service_Name=Service_Name,Description=Description,Price=Price)
        return redirect(view_services)


def delete_services(request,s_id):
    service=add_servicesDB.objects.filter(id=s_id)
    service.delete()
    return redirect(view_services)

# /////////////////////////////////////////////////////////////////////////////////////////////////////

def add_car_model(request):
    car_model=add_brandDB.objects.all()
    return render(request, 'add_car_model.html',{'car_model':car_model})
def save_car_model(request):
    if request.method == 'POST':
        Brand_Name=request.POST.get('brand')
        Car_Model_Name=request.POST.get('model_name')
        Description=request.POST.get('description')
        Color=request.POST.get('color')
        Fuel_Type=request.POST.get('fuel')
    obj4=add_car_modelDB(Brand_Name=Brand_Name,Car_Model_Name=Car_Model_Name,Description=Description,
                         Color=Color,Fuel_Type=Fuel_Type)
    obj4.save()
    return redirect('add_car_model')
def view_car_model(request):
    car=add_car_modelDB.objects.all()
    return render(request, 'view_car_model.html',{'car':car})


def edit_car_model(request,c_id):
    car=add_car_modelDB.objects.get(id=c_id)
    return render(request, 'edit_car_model.html',{'car':car})

def update_car_model(request,c_id):
    if request.method == 'POST':
        Brand_Name = request.POST.get('brand')
        Car_Model_Name = request.POST.get('model_name')
        Description = request.POST.get('description')
        Color = request.POST.get('color')
        Fuel_Type = request.POST.get('fuel')

        add_car_modelDB.objects.filter(id=c_id).update(Brand_Name=Brand_Name,Car_Model_Name=Car_Model_Name,Description=Description,
                         Color=Color,Fuel_Type=Fuel_Type)
        return redirect(view_car_model)


def delete_car_model(request,c_id):
    model=add_car_modelDB.objects.filter(id=c_id)
    model.delete()
    return redirect(view_car_model)

# ////////////////////////////////////////////////////////////////////////////////////////////////////////////////////


def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username__contains=username).exists():
            data=authenticate(username=username, password=password)
            if data is not None:
                login(request, data)
                request.session['username'] = username
                request.session['password'] = password
                return redirect('dashboard')
            else:
                return redirect('admin_login')
        else:
            return redirect('admin_login')

    return render(request, 'admin_login.html')

def logout(request):
    del request.session['username']
    del request.session['password']

    return redirect('admin_login')

def contact_details(request):
    contact= contactDB.objects.all()
    return render(request, 'contact_details.html',{'contact':contact})

def delete_contact(request,d_id):
    delete_contact=contactDB.objects.filter(id=d_id)
    delete_contact.delete()
    return redirect('contact_details')


def view_bookings(request):
    booking=BookingDB.objects.all()
    return render(request, 'view_bookings.html',{'booking':booking})

def delete_bookings(request,b_id):
    delete_booking=BookingDB.objects.filter(id=b_id)
    delete_booking.delete()
    return redirect('view_bookings')
