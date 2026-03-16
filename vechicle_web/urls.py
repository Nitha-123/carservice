from django.urls import path
from vechicle_web import views
urlpatterns = [
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
    path('save_contact/', views.save_contact, name='save_contact'),
    path('booking/', views.booking, name='booking'),
    path('save_booking/', views.save_booking, name='save_booking'),


    path('signup/',views.signup,name='signup'),
    # path('save_signup/', views.save_signup, name='save_signup'),
    path('filtered/<serv_name>/', views.filtered,name='filtered'),

]