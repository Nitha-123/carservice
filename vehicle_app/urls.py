from django.urls import path
from vehicle_app import views

urlpatterns = [
    path('dashboard/',views.dashboard,name='dashboard'),
    path('add_service_center/',views.add_service_center,name='add_service_center'),
    path('save_service_center/',views.save_service_center,name='save_service_center'),
    path('view_service_center/',views.view_service_center,name='view_service_center'),

    path('edit_service_center/<int:cs_id>/',views.edit_service_center,name='edit_service_center'),
    path('update_service_center/<int:cs_id>/',views.update_service_center,name='update_service_center'),
    path('delete_service_center/<int:cs_id>/',views.delete_service_center,name='delete_service_center'),


    # //////////////////////////////////////////////////////////////////////

    path('add_brand/',views.add_brand,name='add_brand'),
    path('save_brand/',views.save_brand,name='save_brand'),
    path('view_brand/',views.view_brand,name='view_brand'),
    path('edit_brand/<int:ab_id>/',views.edit_brand,name='edit_brand'),
    path('update_brand/<int:ab_id>/',views.update_brand,name='update_brand'),
    path('delete_brand/<int:ab_id>/',views.delete_brand,name='delete_brand'),

    # ///////////////////////////////////////////////////////////////////////////////////

    path('add_services/',views.add_services,name='add_services'),
    path('save_services/',views.save_services,name='save_services'),
    path('view_services/',views.view_services,name='view_services'),
    path('edit_services/<int:s_id>/',views.edit_services,name='edit_services'),
    path('update_services/<int:s_id>/',views.update_services,name='update_services'),
    path('delete_services/<int:s_id>/',views.delete_services,name='delete_services'),
    # ////////////////////////////////////////////////////////////////////////////////////////////////////
    path('add_car_model/',views.add_car_model,name='add_car_model'),
    path('save_car_model/',views.save_car_model,name='save_car_model'),
    path('view_car_model/',views.view_car_model,name='view_car_model'),
    path('edit_car_model/<int:c_id>/',views.edit_car_model,name='edit_car_model'),
    path('update_car_model/<int:c_id>/',views.update_car_model,name='update_car_model'),
    path('delete_car_model/<int:c_id>/',views.delete_car_model,name='delete_car_model'),

    # //////////////////////////////////////////////////////////////////////////////////////////////////////////////
    path('',views.admin_login,name='admin_login'),
    path('logout/',views.logout,name='logout'),

    path('contact_details/',views.contact_details,name='contact_details'),
    path('delete_contact/<int:d_id>/',views.delete_contact,name='delete_contact'),
    path('view_bookings/',views.view_bookings,name='view_bookings'),
    path('delete_bookings/<int:b_id>/',views.delete_bookings,name='delete_bookings'),

]